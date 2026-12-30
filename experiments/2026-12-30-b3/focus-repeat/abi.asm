<course_dot>:
     910:      	vxorps	xmm0, xmm0, xmm0
     914:      	cmp	ecx, 0x20
     917:      	jl	0x98d <course_dot+0x7d>
     919:      	mov	rax, qword ptr [rsp + 0x30]
     91e:      	mov	r8d, ecx
     921:      	shr	r8d, 0x5
     925:      	and	ecx, -0x20
     928:      	lea	rcx, [rcx + 2*r8]
     92c:      	xor	r8d, r8d
     92f:      	vpbroadcastw	ymm1, word ptr [rip + 0x8] # 0x940 <course_dot+0x30>
     938:      	nop	dword ptr [rax + rax]
     940:      	vmovdqu	ymm2, ymmword ptr [rax + r8 + 0x2]
     947:      	vpbroadcastw	xmm3, word ptr [rax + r8]
     94d:      	vcvtph2ps	ymm3, xmm3
     952:      	vmovdqu	ymm4, ymmword ptr [r9 + r8 + 0x2]
     959:      	vpabsb	ymm5, ymm4
     95e:      	vpsignb	ymm2, ymm2, ymm4
     963:      	vpmaddubsw	ymm2, ymm5, ymm2
     968:      	vpbroadcastw	xmm4, word ptr [r9 + r8]
     96e:      	vpmaddwd	ymm2, ymm2, ymm1
     972:      	vcvtph2ps	ymm4, xmm4
     977:      	vmulps	ymm3, ymm3, ymm4
     97b:      	vcvtdq2ps	ymm2, ymm2
     97f:      	vfmadd231ps	ymm0, ymm3, ymm2 # ymm0 = (ymm3 * ymm2) + ymm0
     984:      	add	r8, 0x22
     988:      	cmp	rcx, r8
     98b:      	jne	0x940 <course_dot+0x30>
     98d:      	vextractf128	xmm1, ymm0, 0x1
     993:      	vaddps	xmm0, xmm0, xmm1
     997:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     99c:      	vaddps	xmm0, xmm0, xmm1
     9a0:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     9a4:      	vaddss	xmm0, xmm0, xmm1
     9a8:      	vmovss	dword ptr [rdx], xmm0
     9ac:      	vzeroupper
     9af:      	ret
