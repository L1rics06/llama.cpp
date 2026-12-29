// Single-turn Qwen3 demonstration. Read the formatted UTF-8 prompt from stdin.
#include "llama.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

enum { MAX_INPUT = 1536, MAX_OUTPUT = 256 };

// Greedy decoding picks the largest raw score. Softmax is for display only.
static llama_token choose(const float *scores, int count, int step) {
    llama_token best = 0;
    for (int i = 1; i < count; ++i) {
        if (scores[i] > scores[best]) best = i;
    }
    double sum = 0;
    for (int i = 0; i < count; ++i) sum += exp(scores[i] - scores[best]);
    fprintf(stderr, "STEP %d %d %.6f\n", step, best, 1.0 / sum);
    return best;
}

static int generate(struct llama_context *ctx, const struct llama_vocab *vocab,
                    struct llama_batch_ext *batch, int limit) {
    char prompt[16384];
    size_t bytes = fread(prompt, 1, sizeof(prompt), stdin);
    if (!bytes || bytes == sizeof(prompt) || ferror(stdin)) return 1;
    llama_token tokens[MAX_INPUT];
    int n = llama_tokenize(vocab, prompt, (int)bytes, tokens, MAX_INPUT, false, true);
    if (n <= 0) {
        fprintf(stderr, "Prompt exceeds %d tokens or cannot be encoded.\n", MAX_INPUT);
        return 1;
    }
    fprintf(stderr, "INPUT");
    for (int i = 0; i < n; ++i) fprintf(stderr, " %d", tokens[i]);
    fputc('\n', stderr);

    llama_pos pos = 0;
    for (int step = 1; step <= limit; ++step) {
        // First process the entire prompt. Later reuse the KV cache.
        llama_batch_ext_clear(batch);
        for (int i = 0; i < n; ++i, ++pos) {
            int idx = llama_batch_ext_add_token(batch, 0, tokens[i]);
            if (idx < 0 || !llama_batch_ext_set_pos(batch, idx, &pos)) return 1;
        }
        if (!llama_batch_ext_set_output_logits(batch, n - 1, true)) return 1;
        if (llama_process(ctx, LLAMA_PROCESS_TYPE_DECODE, batch) != 0) return 1;
        const float *scores = llama_get_logits_ith(ctx, -1);
        if (!scores) return 1;
        llama_token next = choose(scores, llama_vocab_n_tokens(vocab), step);
        if (llama_vocab_is_eog(vocab, next)) return 0;
        char piece[512];
        int len = llama_token_to_piece(vocab, next, piece, sizeof(piece), 0, true);
        if (len < 0 || fwrite(piece, 1, len, stdout) != (size_t)len) return 1;
        fflush(stdout);
        fprintf(stderr, "BYTES %d\n", len);
        tokens[0] = next;
        n = 1;
    }
    fprintf(stderr, "LIMIT\n");
    return 0;
}

int main(int argc, char **argv) {
#ifdef _WIN32
    _setmode(_fileno(stdin), _O_BINARY);
    _setmode(_fileno(stdout), _O_BINARY);
#endif
    if (argc != 3) return 1;
    int limit = atoi(argv[2]);
    if (limit < 1 || limit > MAX_OUTPUT) return 1;
    llama_backend_init();
    struct llama_model_params mp = llama_model_default_params();
    mp.n_gpu_layers = 0;
    struct llama_model *model = llama_model_load_from_file(argv[1], mp);
    int status = 1;
    if (model) {
        struct llama_context_params cp = llama_context_default_params();
        cp.n_ctx = 2048;
        cp.n_batch = MAX_INPUT;
        cp.n_threads = cp.n_threads_batch = 6;
        struct llama_context *ctx = llama_init_from_model(model, cp);
        if (ctx) {
            struct llama_batch_ext *batch = llama_batch_ext_init(ctx);
            if (batch) {
                status = generate(ctx, llama_model_get_vocab(model), batch, limit);
                llama_batch_ext_free(batch);
            }
            llama_free(ctx);
        }
        llama_model_free(model);
    }
    llama_backend_free();
    return status;
}
