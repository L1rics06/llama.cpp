<swap4>:
     480:      	push	r15
     482:      	push	r14
     484:      	push	r13
     486:      	push	r12
     488:      	push	rsi
     489:      	push	rdi
     48a:      	push	rbx
     48b:      	sub	rsp, 0x70
     48f:      	vmovaps	xmmword ptr [rsp + 0x60], xmm9
     495:      	vmovdqa	xmmword ptr [rsp + 0x50], xmm8
     49b:      	vmovdqa	xmmword ptr [rsp + 0x40], xmm7
     4a1:      	vmovaps	xmmword ptr [rsp + 0x30], xmm6
     4a7:      	mov	r11d, dword ptr [rsp + 0xd0]
     4af:      	test	r11d, r11d
     4b2:      	jle	0x6c6 <swap4+0x246>
     4b8:      	mov	eax, r11d
     4bb:      	mov	r10, rax
     4be:      	shl	r10, 0x5
     4c2:      	lea	r10, [r10 + 2*rax]
     4c6:      	xor	esi, esi
     4c8:      	vpbroadcastb	ymm0, byte ptr [rip + 0x4] # 0x4d5 <swap4+0x55>
     4d1:      	nop	word ptr cs:[rax + rax]
     4e0:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     4e6:      	vpmovmskb	edi, ymm1
     4ea:      	test	edi, edi
     4ec:      	jne	0x6d3 <swap4+0x253>
     4f2:      	add	rsi, 0x22
     4f6:      	cmp	r10, rsi
     4f9:      	jne	0x4e0 <swap4+0x60>
     4fb:      	cmp	r9d, 0x4
     4ff:      	jl	0x6cc <swap4+0x24c>
     505:      	lea	esi, [r9 - 0x4]
     509:      	lea	rdi, [rcx + 0x2]
     50d:      	mov	rbx, rax
     510:      	shl	rbx, 0x7
     514:      	lea	rbx, [rbx + 8*rax]
     518:      	xor	eax, eax
     51a:      	lea	r14, [rip]              # 0x521 <swap4+0xa1>
     521:      	vpbroadcastw	ymm0, word ptr [rip + 0x6] # 0x530 <swap4+0xb0>
     52a:      	nop	word ptr [rax + rax]
     530:      	vpxor	xmm1, xmm1, xmm1
     534:      	xor	r15d, r15d
     537:      	vxorps	xmm2, xmm2, xmm2
     53b:      	vxorps	xmm3, xmm3, xmm3
     53f:      	vxorps	xmm4, xmm4, xmm4
     543:      	nop	word ptr cs:[rax + rax]
     550:      	vmovdqu	ymm6, ymmword ptr [rdx + r15 + 0x2]
     557:      	movzx	r12d, word ptr [rdx + r15]
     55c:      	vmovss	xmm5, dword ptr [r14 + 4*r12]
     562:      	vpabsb	ymm7, ymm6
     567:      	lea	r12, [rdi + r15]
     56b:      	vmovdqu	ymm8, ymmword ptr [rdi + r15]
     571:      	vpsignb	ymm8, ymm8, ymm6
     576:      	vpmaddubsw	ymm8, ymm7, ymm8
     57b:      	vpmaddwd	ymm8, ymm8, ymm0
     57f:      	movzx	r13d, word ptr [rdi + r15 - 0x2]
     585:      	vmulss	xmm9, xmm5, dword ptr [r14 + 4*r13]
     58b:      	vbroadcastss	ymm9, xmm9
     590:      	vcvtdq2ps	ymm8, ymm8
     595:      	vfmadd231ps	ymm4, ymm9, ymm8 # ymm4 = (ymm9 * ymm8) + ymm4
     59a:      	lea	r13, [r12 + r10]
     59e:      	vmovdqu	ymm8, ymmword ptr [r10 + r12]
     5a4:      	vpsignb	ymm8, ymm8, ymm6
     5a9:      	vpmaddubsw	ymm8, ymm7, ymm8
     5ae:      	vpmaddwd	ymm8, ymm8, ymm0
     5b2:      	movzx	r12d, word ptr [r10 + r12 - 0x2]
     5b8:      	vmulss	xmm9, xmm5, dword ptr [r14 + 4*r12]
     5be:      	vbroadcastss	ymm9, xmm9
     5c3:      	vcvtdq2ps	ymm8, ymm8
     5c8:      	vfmadd231ps	ymm3, ymm9, ymm8 # ymm3 = (ymm9 * ymm8) + ymm3
     5cd:      	lea	r12, [r13 + r10]
     5d2:      	vmovdqu	ymm8, ymmword ptr [r10 + r13]
     5d8:      	vpsignb	ymm8, ymm8, ymm6
     5dd:      	vpmaddubsw	ymm8, ymm7, ymm8
     5e2:      	movzx	r13d, word ptr [r10 + r13 - 0x2]
     5e8:      	vmulss	xmm9, xmm5, dword ptr [r14 + 4*r13]
     5ee:      	vpmaddwd	ymm8, ymm8, ymm0
     5f2:      	vbroadcastss	ymm9, xmm9
     5f7:      	vcvtdq2ps	ymm8, ymm8
     5fc:      	vfmadd231ps	ymm2, ymm9, ymm8 # ymm2 = (ymm9 * ymm8) + ymm2
     601:      	vmovdqu	ymm8, ymmword ptr [r10 + r12]
     607:      	vpsignb	ymm6, ymm8, ymm6
     60c:      	vpmaddubsw	ymm6, ymm7, ymm6
     611:      	vpmaddwd	ymm6, ymm6, ymm0
     615:      	movzx	r12d, word ptr [r10 + r12 - 0x2]
     61b:      	vmulss	xmm5, xmm5, dword ptr [r14 + 4*r12]
     621:      	vbroadcastss	ymm5, xmm5
     626:      	vcvtdq2ps	ymm6, ymm6
     62a:      	vfmadd231ps	ymm1, ymm5, ymm6 # ymm1 = (ymm5 * ymm6) + ymm1
     62f:      	add	r15, 0x22
     633:      	cmp	r10, r15
     636:      	jne	0x550 <swap4+0xd0>
     63c:      	vextractf128	xmm5, ymm4, 0x1
     642:      	vaddps	xmm4, xmm4, xmm5
     646:      	vshufpd	xmm5, xmm4, xmm4, 0x1   # xmm5 = xmm4[1,0]
     64b:      	vaddps	xmm4, xmm4, xmm5
     64f:      	vextractf128	xmm5, ymm3, 0x1
     655:      	vaddps	xmm3, xmm3, xmm5
     659:      	vshufpd	xmm5, xmm3, xmm3, 0x1   # xmm5 = xmm3[1,0]
     65e:      	vaddps	xmm3, xmm3, xmm5
     662:      	vextractf128	xmm5, ymm2, 0x1
     668:      	vaddps	xmm2, xmm2, xmm5
     66c:      	vshufpd	xmm5, xmm2, xmm2, 0x1   # xmm5 = xmm2[1,0]
     671:      	vaddps	xmm2, xmm2, xmm5
     675:      	vextractf128	xmm5, ymm1, 0x1
     67b:      	vaddps	xmm1, xmm1, xmm5
     67f:      	vshufpd	xmm5, xmm1, xmm1, 0x1   # xmm5 = xmm1[1,0]
     684:      	vaddps	xmm1, xmm1, xmm5
     688:      	vunpcklps	xmm5, xmm4, xmm3 # xmm5 = xmm4[0],xmm3[0],xmm4[1],xmm3[1]
     68c:      	vmovlhps	xmm5, xmm5, xmm2        # xmm5 = xmm5[0],xmm2[0]
     690:      	vinsertps	xmm5, xmm5, xmm1, 0x30 # xmm5 = xmm5[0,1,2],xmm1[0]
     696:      	vinsertps	xmm3, xmm3, xmm4, 0x4c # xmm3 = xmm4[1],xmm3[1],zero,zero
     69c:      	vshufps	xmm2, xmm3, xmm2, 0xd4  # xmm2 = xmm3[0,1],xmm2[1,3]
     6a1:      	vinsertps	xmm1, xmm2, xmm1, 0x70 # xmm1 = xmm2[0,1,2],xmm1[1]
     6a7:      	vaddps	xmm1, xmm5, xmm1
     6ab:      	vmovups	xmmword ptr [r8 + 4*rax], xmm1
     6b1:      	add	rax, 0x4
     6b5:      	add	rdi, rbx
     6b8:      	cmp	rax, rsi
     6bb:      	jbe	0x530 <swap4+0xb0>
     6c1:      	jmp	0x770 <swap4+0x2f0>
     6c6:      	cmp	r9d, 0x4
     6ca:      	jge	0x702 <swap4+0x282>
     6cc:      	xor	eax, eax
     6ce:      	jmp	0x770 <swap4+0x2f0>
     6d3:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     6d9:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     6df:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     6e5:      	vmovaps	xmm9, xmmword ptr [rsp + 0x60]
     6eb:      	add	rsp, 0x70
     6ef:      	pop	rbx
     6f0:      	pop	rdi
     6f1:      	pop	rsi
     6f2:      	pop	r12
     6f4:      	pop	r13
     6f6:      	pop	r14
     6f8:      	pop	r15
     6fa:      	vzeroupper
     6fd:      	jmp	0x702 <swap4+0x282>
     702:      	lea	eax, [r9 - 0x4]
     706:      	mov	esi, eax
     708:      	shr	esi, 0x2
     70b:      	inc	esi
     70d:      	mov	r10d, esi
     710:      	and	r10d, 0x7
     714:      	cmp	eax, 0x1c
     717:      	jae	0x71d <swap4+0x29d>
     719:      	xor	eax, eax
     71b:      	jmp	0x756 <swap4+0x2d6>
     71d:      	lea	rdi, [r8 + 0x70]
     721:      	shl	rsi, 0x2
     725:      	and	rsi, -0x20
     729:      	xor	eax, eax
     72b:      	vpxor	xmm0, xmm0, xmm0
     72f:      	nop
     730:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x70], ymm0
     736:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x50], ymm0
     73c:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x30], ymm0
     742:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x10], ymm0
     748:      	add	rax, 0x20
     74c:      	cmp	rsi, rax
     74f:      	jne	0x730 <swap4+0x2b0>
     751:      	test	r10, r10
     754:      	je	0x770 <swap4+0x2f0>
     756:      	shl	r10d, 0x2
     75a:      	vpxor	xmm0, xmm0, xmm0
     75e:      	nop
     760:      	vmovdqu	xmmword ptr [r8 + 4*rax], xmm0
     766:      	add	rax, 0x4
     76a:      	add	r10, -0x4
     76e:      	jne	0x760 <swap4+0x2e0>
     770:      	sub	r9d, eax
     773:      	jle	0x8dd <swap4+0x45d>
     779:      	mov	r10d, eax
     77c:      	lea	r10, [r8 + 4*r10]
     780:      	test	r11d, r11d
     783:      	jle	0x88f <swap4+0x40f>
     789:      	imul	eax, r11d
     78d:      	cdqe
     78f:      	mov	r8, rax
     792:      	shl	r8, 0x5
     796:      	lea	rsi, [r8 + 2*rax]
     79a:      	lea	rax, [rcx + rsi]
     79e:      	mov	r8d, r11d
     7a1:      	mov	rdi, r8
     7a4:      	shl	rdi, 0x5
     7a8:      	lea	r8, [rdi + 2*r8]
     7ac:      	xor	edi, edi
     7ae:      	vpbroadcastb	ymm0, byte ptr [rip + 0x4] # 0x7bb <swap4+0x33b>
     7b7:      	nop	word ptr [rax + rax]
     7c0:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rdi + 0x2]
     7c6:      	vpmovmskb	ebx, ymm1
     7ca:      	test	ebx, ebx
     7cc:      	jne	0x8ca <swap4+0x44a>
     7d2:      	add	rdi, 0x22
     7d6:      	cmp	r8, rdi
     7d9:      	jne	0x7c0 <swap4+0x340>
     7db:      	mov	eax, r9d
     7de:      	add	rcx, rsi
     7e1:      	add	rcx, 0x2
     7e5:      	xor	r9d, r9d
     7e8:      	vpbroadcastw	ymm0, word ptr [rip + 0x6] # 0x7f7 <swap4+0x377>
     7f1:      	nop	word ptr cs:[rax + rax]
     800:      	vpxor	xmm1, xmm1, xmm1
     804:      	xor	r11d, r11d
     807:      	nop	word ptr [rax + rax]
     810:      	vmovdqu	ymm2, ymmword ptr [rdx + r11 + 0x2]
     817:      	vpbroadcastw	xmm3, word ptr [rdx + r11]
     81d:      	vcvtph2ps	ymm3, xmm3
     822:      	vmovdqu	ymm4, ymmword ptr [rcx + r11]
     828:      	vpabsb	ymm5, ymm4
     82d:      	vpsignb	ymm2, ymm2, ymm4
     832:      	vpmaddubsw	ymm2, ymm5, ymm2
     837:      	vpbroadcastw	xmm4, word ptr [rcx + r11 - 0x2]
     83e:      	vpmaddwd	ymm2, ymm2, ymm0
     842:      	vcvtph2ps	ymm4, xmm4
     847:      	vmulps	ymm3, ymm3, ymm4
     84b:      	vcvtdq2ps	ymm2, ymm2
     84f:      	vfmadd231ps	ymm1, ymm3, ymm2 # ymm1 = (ymm3 * ymm2) + ymm1
     854:      	add	r11, 0x22
     858:      	cmp	r8, r11
     85b:      	jne	0x810 <swap4+0x390>
     85d:      	vextractf128	xmm2, ymm1, 0x1
     863:      	vaddps	xmm1, xmm1, xmm2
     867:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     86c:      	vaddps	xmm1, xmm1, xmm2
     870:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     874:      	vaddss	xmm1, xmm1, xmm2
     878:      	vmovss	dword ptr [r10 + 4*r9], xmm1
     87e:      	inc	r9
     881:      	add	rcx, r8
     884:      	cmp	r9, rax
     887:      	jne	0x800 <swap4+0x380>
     88d:      	jmp	0x8dd <swap4+0x45d>
     88f:      	mov	r8d, r9d
     892:      	shl	r8, 0x2
     896:      	mov	rcx, r10
     899:      	xor	edx, edx
     89b:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     8a1:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     8a7:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     8ad:      	vmovaps	xmm9, xmmword ptr [rsp + 0x60]
     8b3:      	add	rsp, 0x70
     8b7:      	pop	rbx
     8b8:      	pop	rdi
     8b9:      	pop	rsi
     8ba:      	pop	r12
     8bc:      	pop	r13
     8be:      	pop	r14
     8c0:      	pop	r15
     8c2:      	vzeroupper
     8c5:      	jmp	0x8ca <swap4+0x44a>
     8ca:      	mov	dword ptr [rsp + 0x20], r11d
     8cf:      	mov	rcx, rax
     8d2:      	mov	r8, r10
     8d5:      	vzeroupper
     8d8:      	call	0x8dd <swap4+0x45d>
     8dd:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     8e3:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     8e9:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     8ef:      	vmovaps	xmm9, xmmword ptr [rsp + 0x60]
     8f5:      	add	rsp, 0x70
     8f9:      	pop	rbx
     8fa:      	pop	rdi
     8fb:      	pop	rsi
     8fc:      	pop	r12
     8fe:      	pop	r13
     900:      	pop	r14
     902:      	pop	r15
     904:      	vzeroupper
     907:      	ret
     908:      	nop	dword ptr [rax + rax]
