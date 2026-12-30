<mixed4>:
     1f0:      	push	r15
     1f2:      	push	r14
     1f4:      	push	r12
     1f6:      	push	rsi
     1f7:      	push	rdi
     1f8:      	push	rbx
     1f9:      	sub	rsp, 0x38
     1fd:      	vmovdqa	xmmword ptr [rsp + 0x20], xmm8
     203:      	vmovaps	xmmword ptr [rsp + 0x10], xmm7
     209:      	vmovaps	xmmword ptr [rsp], xmm6
     20e:      	mov	eax, dword ptr [rsp + 0x90]
     215:      	test	eax, eax
     217:      	jle	0x42d <mixed4+0x23d>
     21d:      	mov	r10d, eax
     220:      	mov	r11, r10
     223:      	shl	r11, 0x5
     227:      	lea	r11, [r11 + 2*r10]
     22b:      	xor	esi, esi
     22d:      	vpbroadcastb	ymm0, byte ptr [rip + 0x6] # 0x23c <mixed4+0x4c>
     236:      	nop	word ptr cs:[rax + rax]
     240:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     246:      	vpmovmskb	edi, ymm1
     24a:      	test	edi, edi
     24c:      	jne	0x43b <mixed4+0x24b>
     252:      	add	rsi, 0x22
     256:      	cmp	r11, rsi
     259:      	jne	0x240 <mixed4+0x50>
     25b:      	cmp	r9d, 0x4
     25f:      	jl	0x433 <mixed4+0x243>
     265:      	lea	esi, [r9 - 0x4]
     269:      	mov	rdi, r10
     26c:      	shl	rdi, 0x7
     270:      	lea	rdi, [rdi + 8*r10]
     274:      	xor	r10d, r10d
     277:      	vpbroadcastw	ymm0, word ptr [rip + 0x8] # 0x288 <mixed4+0x98>
     280:      	mov	rbx, rcx
     283:      	nop	word ptr cs:[rax + rax]
     290:      	vpxor	xmm1, xmm1, xmm1
     294:      	xor	r14d, r14d
     297:      	vxorps	xmm2, xmm2, xmm2
     29b:      	vxorps	xmm3, xmm3, xmm3
     29f:      	vxorps	xmm4, xmm4, xmm4
     2a3:      	nop	word ptr cs:[rax + rax]
     2b0:      	vpbroadcastw	xmm5, word ptr [rdx + r14]
     2b6:      	vmovdqu	ymm6, ymmword ptr [rdx + r14 + 0x2]
     2bd:      	vcvtph2ps	ymm5, xmm5
     2c2:      	lea	r15, [rbx + r14]
     2c6:      	vmovdqu	ymm7, ymmword ptr [rbx + r14 + 0x2]
     2cd:      	vpabsb	ymm8, ymm7
     2d2:      	vpsignb	ymm7, ymm6, ymm7
     2d7:      	vpmaddubsw	ymm7, ymm8, ymm7
     2dc:      	vpbroadcastw	xmm8, word ptr [rbx + r14]
     2e2:      	vcvtph2ps	ymm8, xmm8
     2e7:      	vpmaddwd	ymm7, ymm7, ymm0
     2eb:      	vmulps	ymm8, ymm8, ymm5
     2ef:      	vcvtdq2ps	ymm7, ymm7
     2f3:      	vfmadd231ps	ymm4, ymm8, ymm7 # ymm4 = (ymm8 * ymm7) + ymm4
     2f8:      	lea	r12, [r15 + r11]
     2fc:      	vmovdqu	ymm7, ymmword ptr [r11 + r15 + 0x2]
     303:      	vpabsb	ymm8, ymm7
     308:      	vpsignb	ymm7, ymm6, ymm7
     30d:      	vpmaddubsw	ymm7, ymm8, ymm7
     312:      	vpmaddwd	ymm7, ymm7, ymm0
     316:      	vpbroadcastw	xmm8, word ptr [r11 + r15]
     31c:      	vcvtph2ps	ymm8, xmm8
     321:      	vmulps	ymm8, ymm8, ymm5
     325:      	vcvtdq2ps	ymm7, ymm7
     329:      	vfmadd231ps	ymm3, ymm8, ymm7 # ymm3 = (ymm8 * ymm7) + ymm3
     32e:      	lea	r15, [r12 + r11]
     332:      	vmovdqu	ymm7, ymmword ptr [r11 + r12 + 0x2]
     339:      	vpabsb	ymm8, ymm7
     33e:      	vpsignb	ymm7, ymm6, ymm7
     343:      	vpmaddubsw	ymm7, ymm8, ymm7
     348:      	vpbroadcastw	xmm8, word ptr [r11 + r12]
     34e:      	vpmaddwd	ymm7, ymm7, ymm0
     352:      	vcvtph2ps	ymm8, xmm8
     357:      	vmulps	ymm8, ymm8, ymm5
     35b:      	vcvtdq2ps	ymm7, ymm7
     35f:      	vfmadd231ps	ymm2, ymm8, ymm7 # ymm2 = (ymm8 * ymm7) + ymm2
     364:      	vmovdqu	ymm7, ymmword ptr [r11 + r15 + 0x2]
     36b:      	vpabsb	ymm8, ymm7
     370:      	vpsignb	ymm6, ymm6, ymm7
     375:      	vpmaddubsw	ymm6, ymm8, ymm6
     37a:      	vpbroadcastw	xmm7, word ptr [r11 + r15]
     380:      	vpmaddwd	ymm6, ymm6, ymm0
     384:      	vcvtph2ps	ymm7, xmm7
     389:      	vmulps	ymm5, ymm5, ymm7
     38d:      	vcvtdq2ps	ymm6, ymm6
     391:      	vfmadd231ps	ymm1, ymm5, ymm6 # ymm1 = (ymm5 * ymm6) + ymm1
     396:      	add	r14, 0x22
     39a:      	cmp	r11, r14
     39d:      	jne	0x2b0 <mixed4+0xc0>
     3a3:      	vextractf128	xmm5, ymm4, 0x1
     3a9:      	vaddps	xmm4, xmm4, xmm5
     3ad:      	vshufpd	xmm5, xmm4, xmm4, 0x1   # xmm5 = xmm4[1,0]
     3b2:      	vaddps	xmm4, xmm4, xmm5
     3b6:      	vextractf128	xmm5, ymm3, 0x1
     3bc:      	vaddps	xmm3, xmm3, xmm5
     3c0:      	vshufpd	xmm5, xmm3, xmm3, 0x1   # xmm5 = xmm3[1,0]
     3c5:      	vaddps	xmm3, xmm3, xmm5
     3c9:      	vextractf128	xmm5, ymm2, 0x1
     3cf:      	vaddps	xmm2, xmm2, xmm5
     3d3:      	vshufpd	xmm5, xmm2, xmm2, 0x1   # xmm5 = xmm2[1,0]
     3d8:      	vaddps	xmm2, xmm2, xmm5
     3dc:      	vextractf128	xmm5, ymm1, 0x1
     3e2:      	vaddps	xmm1, xmm1, xmm5
     3e6:      	vshufpd	xmm5, xmm1, xmm1, 0x1   # xmm5 = xmm1[1,0]
     3eb:      	vaddps	xmm1, xmm1, xmm5
     3ef:      	vunpcklps	xmm5, xmm4, xmm3 # xmm5 = xmm4[0],xmm3[0],xmm4[1],xmm3[1]
     3f3:      	vmovlhps	xmm5, xmm5, xmm2        # xmm5 = xmm5[0],xmm2[0]
     3f7:      	vinsertps	xmm5, xmm5, xmm1, 0x30 # xmm5 = xmm5[0,1,2],xmm1[0]
     3fd:      	vinsertps	xmm3, xmm3, xmm4, 0x4c # xmm3 = xmm4[1],xmm3[1],zero,zero
     403:      	vshufps	xmm2, xmm3, xmm2, 0xd4  # xmm2 = xmm3[0,1],xmm2[1,3]
     408:      	vinsertps	xmm1, xmm2, xmm1, 0x70 # xmm1 = xmm2[0,1,2],xmm1[1]
     40e:      	vaddps	xmm1, xmm5, xmm1
     412:      	vmovups	xmmword ptr [r8 + 4*r10], xmm1
     418:      	add	r10, 0x4
     41c:      	add	rbx, rdi
     41f:      	cmp	r10, rsi
     422:      	jbe	0x290 <mixed4+0xa0>
     428:      	jmp	0x4f0 <mixed4+0x300>
     42d:      	cmp	r9d, 0x4
     431:      	jge	0x461 <mixed4+0x271>
     433:      	xor	r10d, r10d
     436:      	jmp	0x4f0 <mixed4+0x300>
     43b:      	vmovaps	xmm6, xmmword ptr [rsp]
     440:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     446:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     44c:      	add	rsp, 0x38
     450:      	pop	rbx
     451:      	pop	rdi
     452:      	pop	rsi
     453:      	pop	r12
     455:      	pop	r14
     457:      	pop	r15
     459:      	vzeroupper
     45c:      	jmp	0x461 <mixed4+0x271>
     461:      	lea	r10d, [r9 - 0x4]
     465:      	mov	esi, r10d
     468:      	shr	esi, 0x2
     46b:      	inc	esi
     46d:      	mov	r11d, esi
     470:      	and	r11d, 0x7
     474:      	cmp	r10d, 0x1c
     478:      	jae	0x47f <mixed4+0x28f>
     47a:      	xor	r10d, r10d
     47d:      	jmp	0x4ca <mixed4+0x2da>
     47f:      	lea	rdi, [r8 + 0x70]
     483:      	shl	rsi, 0x2
     487:      	and	rsi, -0x20
     48b:      	xor	r10d, r10d
     48e:      	vpxor	xmm0, xmm0, xmm0
     492:      	nop	word ptr cs:[rax + rax]
     4a0:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     4a7:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     4ae:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     4b5:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     4bc:      	add	r10, 0x20
     4c0:      	cmp	rsi, r10
     4c3:      	jne	0x4a0 <mixed4+0x2b0>
     4c5:      	test	r11, r11
     4c8:      	je	0x4f0 <mixed4+0x300>
     4ca:      	shl	r11d, 0x2
     4ce:      	vpxor	xmm0, xmm0, xmm0
     4d2:      	nop	word ptr cs:[rax + rax]
     4e0:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     4e6:      	add	r10, 0x4
     4ea:      	add	r11, -0x4
     4ee:      	jne	0x4e0 <mixed4+0x2f0>
     4f0:      	cmp	r10d, r9d
     4f3:      	jge	0x5bd <mixed4+0x3cd>
     4f9:      	mov	r11d, r10d
     4fc:      	test	eax, eax
     4fe:      	jle	0x5df <mixed4+0x3ef>
     504:      	mov	r9d, r9d
     507:      	mov	eax, eax
     509:      	mov	r10, rax
     50c:      	shl	r10, 0x5
     510:      	lea	rax, [r10 + 2*rax]
     514:      	mov	r10, rax
     517:      	imul	r10, r11
     51b:      	add	rcx, r10
     51e:      	add	rcx, 0x2
     522:      	vpbroadcastw	ymm0, word ptr [rip + 0x8] # 0x533 <mixed4+0x343>
     52b:      	nop	dword ptr [rax + rax]
     530:      	vpxor	xmm1, xmm1, xmm1
     534:      	xor	r10d, r10d
     537:      	nop	word ptr [rax + rax]
     540:      	vpbroadcastw	xmm2, word ptr [rdx + r10]
     546:      	vcvtph2ps	ymm2, xmm2
     54b:      	vmovdqu	ymm3, ymmword ptr [rdx + r10 + 0x2]
     552:      	vmovdqu	ymm4, ymmword ptr [rcx + r10]
     558:      	vpabsb	ymm5, ymm4
     55d:      	vpsignb	ymm3, ymm3, ymm4
     562:      	vpmaddubsw	ymm3, ymm5, ymm3
     567:      	vpbroadcastw	xmm4, word ptr [rcx + r10 - 0x2]
     56e:      	vpmaddwd	ymm3, ymm3, ymm0
     572:      	vcvtph2ps	ymm4, xmm4
     577:      	vmulps	ymm2, ymm2, ymm4
     57b:      	vcvtdq2ps	ymm3, ymm3
     57f:      	vfmadd231ps	ymm1, ymm2, ymm3 # ymm1 = (ymm2 * ymm3) + ymm1
     584:      	add	r10, 0x22
     588:      	cmp	rax, r10
     58b:      	jne	0x540 <mixed4+0x350>
     58d:      	vextractf128	xmm2, ymm1, 0x1
     593:      	vaddps	xmm1, xmm1, xmm2
     597:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     59c:      	vaddps	xmm1, xmm1, xmm2
     5a0:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     5a4:      	vaddss	xmm1, xmm1, xmm2
     5a8:      	vmovss	dword ptr [r8 + 4*r11], xmm1
     5ae:      	inc	r11
     5b1:      	add	rcx, rax
     5b4:      	cmp	r11, r9
     5b7:      	jne	0x530 <mixed4+0x340>
     5bd:      	vmovaps	xmm6, xmmword ptr [rsp]
     5c2:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     5c8:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     5ce:      	add	rsp, 0x38
     5d2:      	pop	rbx
     5d3:      	pop	rdi
     5d4:      	pop	rsi
     5d5:      	pop	r12
     5d7:      	pop	r14
     5d9:      	pop	r15
     5db:      	vzeroupper
     5de:      	ret
     5df:      	lea	rcx, [r8 + 4*r11]
     5e3:      	not	r10d
     5e6:      	add	r9d, r10d
     5e9:      	lea	r8, [4*r9 + 0x4]
     5f1:      	xor	edx, edx
     5f3:      	vmovaps	xmm6, xmmword ptr [rsp]
     5f8:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     5fe:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     604:      	add	rsp, 0x38
     608:      	pop	rbx
     609:      	pop	rdi
     60a:      	pop	rsi
     60b:      	pop	r12
     60d:      	pop	r14
     60f:      	pop	r15
     611:      	vzeroupper
     614:      	jmp	0x619 <mixed4+0x429>
