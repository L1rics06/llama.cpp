<ggml_vec_dot_q8_0_q8_0>:
       0:      	mov	qword ptr [rsp + 0x10], rbx
       5:      	mov	qword ptr [rsp + 0x18], rsi
       a:      	push	rdi
       b:      	push	r12
       d:      	push	r15
       f:      	sub	rsp, 0x30
      13:      	mov	rdi, qword ptr [rsp + 0x78]
      18:      	lea	r12, [rip]              # 0x1f <ggml_vec_dot_q8_0_q8_0+0x1f>
      1f:      	mov	r15, rdx
      22:      	mov	eax, ecx
      24:      	cdq
      25:      	xor	r11d, r11d
      28:      	and	edx, 0x1f
      2b:      	mov	rbx, r9
      2e:      	add	eax, edx
      30:      	sar	eax, 0x5
      33:      	mov	esi, eax
      35:      	vmovaps	xmmword ptr [rsp + 0x10], xmm7
      3b:      	vmovaps	xmmword ptr [rsp], xmm8
      40:      	vmovdqu	ymm8, ymmword ptr [rip] # 0x48 <ggml_vec_dot_q8_0_q8_0+0x48>
      48:      	vxorps	xmm7, xmm7, xmm7
      4c:      	cmp	eax, 0x4
      4f:      	jl	0x1bb <ggml_vec_dot_q8_0_q8_0+0x1bb>
      55:      	mov	qword ptr [rsp + 0x50], r14
      5a:      	lea	r14d, [rax - 0x3]
      5e:      	vmovaps	xmmword ptr [rsp + 0x20], xmm6
      64:      	nop	dword ptr [rax]
      68:      	nop	dword ptr [rax + rax]
      70:      	movsxd	rcx, r11d
      73:      	add	r11d, 0x4
      77:      	imul	rdx, rcx, 0x22
      7b:      	lea	rax, [rcx + 0x1]
      7f:      	imul	r8, rax, 0x22
      83:      	vmovdqu	ymm1, ymmword ptr [rdx + rbx + 0x2]
      89:      	vmovdqu	ymm0, ymmword ptr [rdx + rdi + 0x2]
      8f:      	vpsignb	ymm2, ymm0, ymm1
      94:      	vpsignb	ymm1, ymm1, ymm1
      99:      	vmovdqu	ymm4, ymmword ptr [r8 + rbx + 0x2]
      a0:      	vpmaddubsw	ymm2, ymm1, ymm2
      a5:      	vpmaddwd	ymm0, ymm2, ymm8
      aa:      	vcvtdq2ps	ymm3, ymm0
      ae:      	lea	rax, [rcx + 0x2]
      b2:      	imul	r9, rax, 0x22
      b6:      	lea	rax, [rcx + 0x3]
      ba:      	movzx	ecx, word ptr [rdx + rbx]
      be:      	imul	r10, rax, 0x22
      c2:      	movzx	eax, word ptr [rdx + rdi]
      c6:      	vmovss	xmm0, dword ptr [r12 + 4*rcx]
      cc:      	movzx	ecx, word ptr [r8 + rdi]
      d1:      	vmovdqu	ymm5, ymmword ptr [r9 + rbx + 0x2]
      d8:      	vmulss	xmm1, xmm0, dword ptr [r12 + 4*rax]
      de:      	movzx	eax, word ptr [r8 + rbx]
      e3:      	vmovdqu	ymm0, ymmword ptr [r8 + rdi + 0x2]
      ea:      	vmovdqu	ymm6, ymmword ptr [r10 + rbx + 0x2]
      f1:      	vbroadcastss	ymm1, xmm1
      f6:      	vfmadd231ps	ymm7, ymm1, ymm3 # ymm7 = (ymm1 * ymm3) + ymm7
      fb:      	vpsignb	ymm2, ymm0, ymm4
     100:      	vpsignb	ymm1, ymm4, ymm4
     105:      	vpmaddubsw	ymm2, ymm1, ymm2
     10a:      	vpmaddwd	ymm0, ymm2, ymm8
     10f:      	vcvtdq2ps	ymm3, ymm0
     113:      	vmovss	xmm0, dword ptr [r12 + 4*rcx]
     119:      	movzx	ecx, word ptr [r9 + rbx]
     11e:      	vmulss	xmm1, xmm0, dword ptr [r12 + 4*rax]
     124:      	movzx	eax, word ptr [r9 + rdi]
     129:      	vmovdqu	ymm0, ymmword ptr [r9 + rdi + 0x2]
     130:      	vbroadcastss	ymm1, xmm1
     135:      	vfmadd231ps	ymm7, ymm1, ymm3 # ymm7 = (ymm1 * ymm3) + ymm7
     13a:      	vpsignb	ymm2, ymm0, ymm5
     13f:      	vpsignb	ymm1, ymm5, ymm5
     144:      	vpmaddubsw	ymm2, ymm1, ymm2
     149:      	vpmaddwd	ymm0, ymm2, ymm8
     14e:      	vcvtdq2ps	ymm3, ymm0
     152:      	vmovss	xmm0, dword ptr [r12 + 4*rcx]
     158:      	movzx	ecx, word ptr [r10 + rdi]
     15d:      	vmulss	xmm1, xmm0, dword ptr [r12 + 4*rax]
     163:      	movzx	eax, word ptr [r10 + rbx]
     168:      	vmovdqu	ymm0, ymmword ptr [r10 + rdi + 0x2]
     16f:      	vbroadcastss	ymm1, xmm1
     174:      	vfmadd231ps	ymm7, ymm1, ymm3 # ymm7 = (ymm1 * ymm3) + ymm7
     179:      	vpsignb	ymm1, ymm6, ymm6
     17e:      	vpsignb	ymm2, ymm0, ymm6
     183:      	vpmaddubsw	ymm2, ymm1, ymm2
     188:      	vpmaddwd	ymm0, ymm2, ymm8
     18d:      	vcvtdq2ps	ymm3, ymm0
     191:      	vmovss	xmm0, dword ptr [r12 + 4*rcx]
     197:      	vmulss	xmm1, xmm0, dword ptr [r12 + 4*rax]
     19d:      	vbroadcastss	ymm1, xmm1
     1a2:      	vfmadd231ps	ymm7, ymm1, ymm3 # ymm7 = (ymm1 * ymm3) + ymm7
     1a7:      	cmp	r11d, r14d
     1aa:      	jl	0x70 <ggml_vec_dot_q8_0_q8_0+0x70>
     1b0:      	vmovaps	xmm6, xmmword ptr [rsp + 0x20]
     1b6:      	mov	r14, qword ptr [rsp + 0x50]
     1bb:      	cmp	r11d, esi
     1be:      	jge	0x214 <ggml_vec_dot_q8_0_q8_0+0x214>
     1c0:      	movsxd	rdx, r11d
     1c3:      	imul	rax, rdx, 0x22
     1c7:      	inc	r11d
     1ca:      	inc	rdx
     1cd:      	movzx	ecx, word ptr [rax + rbx]
     1d1:      	vmovdqu	ymm1, ymmword ptr [rax + rbx + 0x2]
     1d7:      	vmovdqu	ymm0, ymmword ptr [rax + rdi + 0x2]
     1dd:      	movzx	eax, word ptr [rax + rdi]
     1e1:      	vpsignb	ymm2, ymm0, ymm1
     1e6:      	vpsignb	ymm1, ymm1, ymm1
     1eb:      	vpmaddubsw	ymm2, ymm1, ymm2
     1f0:      	vpmaddwd	ymm0, ymm2, ymm8
     1f5:      	vcvtdq2ps	ymm3, ymm0
     1f9:      	vmovss	xmm0, dword ptr [r12 + 4*rcx]
     1ff:      	vmulss	xmm1, xmm0, dword ptr [r12 + 4*rax]
     205:      	vbroadcastss	ymm1, xmm1
     20a:      	vfmadd231ps	ymm7, ymm1, ymm3 # ymm7 = (ymm1 * ymm3) + ymm7
     20f:      	cmp	r11d, esi
     212:      	jl	0x1c3 <ggml_vec_dot_q8_0_q8_0+0x1c3>
     214:      	vextractf128	xmm0, ymm7, 0x1
     21a:      	vaddps	xmm1, xmm0, xmm7
     21e:      	vmovhlps	xmm0, xmm1, xmm1        # xmm0 = xmm1[1,1]
     222:      	vaddps	xmm2, xmm0, xmm1
     226:      	vmovshdup	xmm1, xmm2      # xmm1 = xmm2[1,1,3,3]
     22a:      	vaddss	xmm2, xmm2, xmm1
     22e:      	vmovss	dword ptr [r15], xmm2
     233:      	vzeroupper
     236:      	mov	rbx, qword ptr [rsp + 0x58]
     23b:      	mov	rsi, qword ptr [rsp + 0x60]
     240:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     246:      	vmovaps	xmm8, xmmword ptr [rsp]
     24b:      	add	rsp, 0x30
     24f:      	pop	r15
     251:      	pop	r12
     253:      	pop	rdi
     254:      	ret
