<course_dot>:
       0:      	vxorps	xmm0, xmm0, xmm0
       4:      	cmp	ecx, 0x20
       7:      	jl	0x7d <course_dot+0x7d>
       9:      	mov	rax, qword ptr [rsp + 0x30]
       e:      	mov	r8d, ecx
      11:      	shr	r8d, 0x5
      15:      	and	ecx, -0x20
      18:      	lea	rcx, [rcx + 2*r8]
      1c:      	xor	r8d, r8d
      1f:      	vpbroadcastw	ymm1, word ptr [rip] # 0x28 <course_dot+0x28>
      28:      	nop	dword ptr [rax + rax]
      30:      	vmovdqu	ymm2, ymmword ptr [rax + r8 + 0x2]
      37:      	vpbroadcastw	xmm3, word ptr [rax + r8]
      3d:      	vcvtph2ps	ymm3, xmm3
      42:      	vmovdqu	ymm4, ymmword ptr [r9 + r8 + 0x2]
      49:      	vpabsb	ymm5, ymm4
      4e:      	vpsignb	ymm2, ymm2, ymm4
      53:      	vpmaddubsw	ymm2, ymm5, ymm2
      58:      	vpbroadcastw	xmm4, word ptr [r9 + r8]
      5e:      	vpmaddwd	ymm2, ymm2, ymm1
      62:      	vcvtph2ps	ymm4, xmm4
      67:      	vmulps	ymm3, ymm3, ymm4
      6b:      	vcvtdq2ps	ymm2, ymm2
      6f:      	vfmadd231ps	ymm0, ymm3, ymm2 # ymm0 = (ymm3 * ymm2) + ymm0
      74:      	add	r8, 0x22
      78:      	cmp	rcx, r8
      7b:      	jne	0x30 <course_dot+0x30>
      7d:      	vextractf128	xmm1, ymm0, 0x1
      83:      	vaddps	xmm0, xmm0, xmm1
      87:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
      8c:      	vaddps	xmm0, xmm0, xmm1
      90:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
      94:      	vaddss	xmm0, xmm0, xmm1
      98:      	vmovss	dword ptr [rdx], xmm0
      9c:      	vzeroupper
      9f:      	ret
