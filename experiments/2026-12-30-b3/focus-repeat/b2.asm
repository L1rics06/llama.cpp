<four_rows>:
     2c0:      	push	r15
     2c2:      	push	r14
     2c4:      	push	r13
     2c6:      	push	r12
     2c8:      	push	rsi
     2c9:      	push	rdi
     2ca:      	push	rbp
     2cb:      	push	rbx
     2cc:      	sub	rsp, 0x68
     2d0:      	vmovdqa	xmmword ptr [rsp + 0x50], xmm9
     2d6:      	vmovdqa	xmmword ptr [rsp + 0x40], xmm8
     2dc:      	vmovdqa	xmmword ptr [rsp + 0x30], xmm7
     2e2:      	vmovaps	xmmword ptr [rsp + 0x20], xmm6
     2e8:      	mov	esi, dword ptr [rsp + 0xd0]
     2ef:      	xor	r10d, r10d
     2f2:      	mov	edi, r9d
     2f5:      	sub	edi, 0x4
     2f8:      	jl	0x508 <four_rows+0x248>
     2fe:      	test	esi, esi
     300:      	jle	0x5e9 <four_rows+0x329>
     306:      	lea	eax, [rsi + rsi]
     309:      	movsxd	r10, esi
     30c:      	movsxd	rbx, eax
     30f:      	lea	eax, [rsi + 2*rsi]
     312:      	movsxd	r11, eax
     315:      	mov	eax, edi
     317:      	mov	r15d, esi
     31a:      	mov	rdi, r11
     31d:      	shl	rdi, 0x5
     321:      	lea	r11, [rdi + 2*r11]
     325:      	add	r11, rcx
     328:      	mov	rdi, r15
     32b:      	shl	rdi, 0x7
     32f:      	lea	rdi, [rdi + 8*r15]
     333:      	mov	r14, rbx
     336:      	shl	r14, 0x5
     33a:      	lea	rbx, [r14 + 2*rbx]
     33e:      	add	rbx, rcx
     341:      	mov	r14, r10
     344:      	shl	r14, 0x5
     348:      	lea	r14, [r14 + 2*r10]
     34c:      	add	r14, rcx
     34f:      	mov	r10, r15
     352:      	shl	r10, 0x5
     356:      	lea	r15, [r10 + 2*r15]
     35a:      	xor	r10d, r10d
     35d:      	mov	r12, rcx
     360:      	vxorps	xmm2, xmm2, xmm2
     364:      	xor	r13d, r13d
     367:      	vxorps	xmm0, xmm0, xmm0
     36b:      	vxorps	xmm1, xmm1, xmm1
     36f:      	vxorps	xmm3, xmm3, xmm3
     373:      	nop	word ptr cs:[rax + rax]
     380:      	vpbroadcastw	xmm4, word ptr [rdx + r13]
     386:      	vcvtph2ps	ymm4, xmm4
     38b:      	vpmovsxbw	ymm5, xmmword ptr [rdx + r13 + 0x2]
     392:      	vpmovsxbw	ymm6, xmmword ptr [rdx + r13 + 0x12]
     399:      	vpmovsxbw	ymm7, xmmword ptr [r12 + r13 + 0x2]
     3a0:      	vpmovsxbw	ymm8, xmmword ptr [r12 + r13 + 0x12]
     3a7:      	vpmaddwd	ymm8, ymm8, ymm6
     3ab:      	vpmaddwd	ymm7, ymm7, ymm5
     3af:      	vpaddd	ymm7, ymm8, ymm7
     3b3:      	vcvtdq2ps	ymm7, ymm7
     3b7:      	vpbroadcastw	xmm8, word ptr [r12 + r13]
     3bd:      	vcvtph2ps	ymm8, xmm8
     3c2:      	vmulps	ymm8, ymm8, ymm4
     3c6:      	vmulps	ymm7, ymm8, ymm7
     3ca:      	vpmovsxbw	ymm8, xmmword ptr [r14 + r13 + 0x2]
     3d1:      	vpmovsxbw	ymm9, xmmword ptr [r14 + r13 + 0x12]
     3d8:      	vaddps	ymm2, ymm2, ymm7
     3dc:      	vpmaddwd	ymm7, ymm9, ymm6
     3e0:      	vpmaddwd	ymm8, ymm8, ymm5
     3e4:      	vpaddd	ymm7, ymm8, ymm7
     3e8:      	vpbroadcastw	xmm8, word ptr [r14 + r13]
     3ee:      	vcvtph2ps	ymm8, xmm8
     3f3:      	vcvtdq2ps	ymm7, ymm7
     3f7:      	vmulps	ymm8, ymm8, ymm4
     3fb:      	vmulps	ymm7, ymm8, ymm7
     3ff:      	vaddps	ymm3, ymm3, ymm7
     403:      	vpmovsxbw	ymm7, xmmword ptr [rbx + r13 + 0x2]
     40a:      	vpmovsxbw	ymm8, xmmword ptr [rbx + r13 + 0x12]
     411:      	vpmaddwd	ymm8, ymm8, ymm6
     415:      	vpmaddwd	ymm7, ymm7, ymm5
     419:      	vpaddd	ymm7, ymm8, ymm7
     41d:      	vcvtdq2ps	ymm7, ymm7
     421:      	vpbroadcastw	xmm8, word ptr [rbx + r13]
     427:      	vcvtph2ps	ymm8, xmm8
     42c:      	vmulps	ymm8, ymm8, ymm4
     430:      	vmulps	ymm7, ymm8, ymm7
     434:      	vpmovsxbw	ymm8, xmmword ptr [r11 + r13 + 0x2]
     43b:      	vaddps	ymm1, ymm1, ymm7
     43f:      	vpmovsxbw	ymm7, xmmword ptr [r11 + r13 + 0x12]
     446:      	vpmaddwd	ymm6, ymm7, ymm6
     44a:      	vpmaddwd	ymm5, ymm8, ymm5
     44e:      	vpaddd	ymm5, ymm5, ymm6
     452:      	vpbroadcastw	xmm6, word ptr [r11 + r13]
     458:      	vcvtdq2ps	ymm5, ymm5
     45c:      	vcvtph2ps	ymm6, xmm6
     461:      	vmulps	ymm4, ymm4, ymm6
     465:      	vmulps	ymm4, ymm4, ymm5
     469:      	vaddps	ymm0, ymm0, ymm4
     46d:      	add	r13, 0x22
     471:      	cmp	r15, r13
     474:      	jne	0x380 <four_rows+0xc0>
     47a:      	vextractf128	xmm4, ymm2, 0x1
     480:      	vaddps	xmm2, xmm2, xmm4
     484:      	vshufpd	xmm4, xmm2, xmm2, 0x1   # xmm4 = xmm2[1,0]
     489:      	vaddps	xmm2, xmm2, xmm4
     48d:      	vextractf128	xmm4, ymm3, 0x1
     493:      	vaddps	xmm3, xmm3, xmm4
     497:      	vshufpd	xmm4, xmm3, xmm3, 0x1   # xmm4 = xmm3[1,0]
     49c:      	vaddps	xmm3, xmm3, xmm4
     4a0:      	vextractf128	xmm4, ymm1, 0x1
     4a6:      	vaddps	xmm1, xmm1, xmm4
     4aa:      	vshufpd	xmm4, xmm1, xmm1, 0x1   # xmm4 = xmm1[1,0]
     4af:      	vaddps	xmm1, xmm1, xmm4
     4b3:      	vextractf128	xmm4, ymm0, 0x1
     4b9:      	vaddps	xmm0, xmm0, xmm4
     4bd:      	vshufpd	xmm4, xmm0, xmm0, 0x1   # xmm4 = xmm0[1,0]
     4c2:      	vaddps	xmm0, xmm0, xmm4
     4c6:      	vunpcklps	xmm4, xmm2, xmm3 # xmm4 = xmm2[0],xmm3[0],xmm2[1],xmm3[1]
     4ca:      	vmovlhps	xmm4, xmm4, xmm1        # xmm4 = xmm4[0],xmm1[0]
     4ce:      	vinsertps	xmm4, xmm4, xmm0, 0x30 # xmm4 = xmm4[0,1,2],xmm0[0]
     4d4:      	vinsertps	xmm2, xmm3, xmm2, 0x4c # xmm2 = xmm2[1],xmm3[1],zero,zero
     4da:      	vshufps	xmm1, xmm2, xmm1, 0xd4  # xmm1 = xmm2[0,1],xmm1[1,3]
     4df:      	vinsertps	xmm0, xmm1, xmm0, 0x70 # xmm0 = xmm1[0,1,2],xmm0[1]
     4e5:      	vaddps	xmm0, xmm4, xmm0
     4e9:      	vmovups	xmmword ptr [r8 + 4*r10], xmm0
     4ef:      	add	r10, 0x4
     4f3:      	add	r11, rdi
     4f6:      	add	rbx, rdi
     4f9:      	add	r14, rdi
     4fc:      	add	r12, rdi
     4ff:      	cmp	r10, rax
     502:      	jbe	0x360 <four_rows+0xa0>
     508:      	sub	r9d, r10d
     50b:      	jle	0x62d <four_rows+0x36d>
     511:      	mov	eax, r10d
     514:      	lea	rax, [r8 + 4*rax]
     518:      	test	esi, esi
     51a:      	jle	0x659 <four_rows+0x399>
     520:      	imul	r10d, esi
     524:      	movsxd	r8, r10d
     527:      	mov	r10, r8
     52a:      	shl	r10, 0x5
     52e:      	lea	r8, [r10 + 2*r8]
     532:      	add	rcx, r8
     535:      	mov	r10d, esi
     538:      	mov	r8d, r9d
     53b:      	mov	r9, r10
     53e:      	shl	r9, 0x5
     542:      	lea	r9, [r9 + 2*r10]
     546:      	xor	r10d, r10d
     549:      	nop	dword ptr [rax]
     550:      	vxorps	xmm0, xmm0, xmm0
     554:      	xor	r11d, r11d
     557:      	nop	word ptr [rax + rax]
     560:      	vpbroadcastw	xmm1, word ptr [rdx + r11]
     566:      	vcvtph2ps	ymm1, xmm1
     56b:      	vpmovsxbw	ymm2, xmmword ptr [rdx + r11 + 0x2]
     572:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x12]
     579:      	vpmovsxbw	ymm4, xmmword ptr [rcx + r11 + 0x2]
     580:      	vpmaddwd	ymm2, ymm4, ymm2
     584:      	vpmovsxbw	ymm4, xmmword ptr [rcx + r11 + 0x12]
     58b:      	vpmaddwd	ymm3, ymm4, ymm3
     58f:      	vpaddd	ymm2, ymm2, ymm3
     593:      	vpbroadcastw	xmm3, word ptr [rcx + r11]
     599:      	vcvtdq2ps	ymm2, ymm2
     59d:      	vcvtph2ps	ymm3, xmm3
     5a2:      	vmulps	ymm1, ymm1, ymm3
     5a6:      	vmulps	ymm1, ymm1, ymm2
     5aa:      	vaddps	ymm0, ymm0, ymm1
     5ae:      	add	r11, 0x22
     5b2:      	cmp	r9, r11
     5b5:      	jne	0x560 <four_rows+0x2a0>
     5b7:      	vextractf128	xmm1, ymm0, 0x1
     5bd:      	vaddps	xmm0, xmm0, xmm1
     5c1:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     5c6:      	vaddps	xmm0, xmm0, xmm1
     5ca:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     5ce:      	vaddss	xmm0, xmm0, xmm1
     5d2:      	vmovss	dword ptr [rax + 4*r10], xmm0
     5d8:      	inc	r10
     5db:      	add	rcx, r9
     5de:      	cmp	r10, r8
     5e1:      	jne	0x550 <four_rows+0x290>
     5e7:      	jmp	0x62d <four_rows+0x36d>
     5e9:      	mov	eax, edi
     5eb:      	shr	eax, 0x2
     5ee:      	shl	rax, 0x4
     5f2:      	add	rax, 0x10
     5f6:      	mov	rbx, rcx
     5f9:      	mov	rcx, r8
     5fc:      	mov	r14, rdx
     5ff:      	xor	edx, edx
     601:      	mov	r15, r8
     604:      	mov	r8, rax
     607:      	mov	ebp, r9d
     60a:      	call	0x60f <four_rows+0x34f>
     60f:      	mov	r8, r15
     612:      	mov	r9d, ebp
     615:      	mov	rcx, rbx
     618:      	mov	rdx, r14
     61b:      	and	edi, -0x4
     61e:      	add	edi, 0x4
     621:      	mov	r10d, edi
     624:      	sub	r9d, r10d
     627:      	jg	0x511 <four_rows+0x251>
     62d:      	vmovaps	xmm6, xmmword ptr [rsp + 0x20]
     633:      	vmovaps	xmm7, xmmword ptr [rsp + 0x30]
     639:      	vmovaps	xmm8, xmmword ptr [rsp + 0x40]
     63f:      	vmovaps	xmm9, xmmword ptr [rsp + 0x50]
     645:      	add	rsp, 0x68
     649:      	pop	rbx
     64a:      	pop	rbp
     64b:      	pop	rdi
     64c:      	pop	rsi
     64d:      	pop	r12
     64f:      	pop	r13
     651:      	pop	r14
     653:      	pop	r15
     655:      	vzeroupper
     658:      	ret
     659:      	mov	r8d, r9d
     65c:      	shl	r8, 0x2
     660:      	mov	rcx, rax
     663:      	xor	edx, edx
     665:      	vmovaps	xmm6, xmmword ptr [rsp + 0x20]
     66b:      	vmovaps	xmm7, xmmword ptr [rsp + 0x30]
     671:      	vmovaps	xmm8, xmmword ptr [rsp + 0x40]
     677:      	vmovaps	xmm9, xmmword ptr [rsp + 0x50]
     67d:      	add	rsp, 0x68
     681:      	pop	rbx
     682:      	pop	rbp
     683:      	pop	rdi
     684:      	pop	rsi
     685:      	pop	r12
     687:      	pop	r13
     689:      	pop	r14
     68b:      	pop	r15
     68d:      	vzeroupper
     690:      	jmp	0x695 <four_rows+0x3d5>
