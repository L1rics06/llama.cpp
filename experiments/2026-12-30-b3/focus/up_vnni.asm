<upstream_vnni>:
       0:      	push	rsi
       1:      	mov	rax, qword ptr [rsp + 0x38]
       6:      	lea	r8d, [rcx + 0x1f]
       a:      	test	ecx, ecx
       c:      	cmovns	r8d, ecx
      10:      	sar	r8d, 0x5
      14:      	cmp	ecx, 0x20
      17:      	jl	0x93 <upstream_vnni+0x93>
      19:      	mov	ecx, r8d
      1c:      	mov	r10, rcx
      1f:      	shl	r10, 0x5
      23:      	lea	rcx, [r10 + 2*rcx]
      27:      	vxorps	xmm0, xmm0, xmm0
      2b:      	xor	r10d, r10d
      2e:      	lea	r11, [rip]              # 0x35 <upstream_vnni+0x35>
      35:      	nop	word ptr cs:[rax + rax]
      40:      	movzx	esi, word ptr [r9 + r10]
      45:      	vmovss	xmm1, dword ptr [r11 + 4*rsi]
      4b:      	movzx	esi, word ptr [rax + r10]
      50:      	vmulss	xmm1, xmm1, dword ptr [r11 + 4*rsi]
      56:      	vbroadcastss	ymm1, xmm1
      5b:      	vmovdqu	ymm2, ymmword ptr [r9 + r10 + 0x2]
      62:      	vmovdqu	ymm3, ymmword ptr [rax + r10 + 0x2]
      69:      	vpsignb	ymm4, ymm2, ymm2
      6e:      	vpsignb	ymm2, ymm3, ymm2
      73:      	vpxor	xmm3, xmm3, xmm3
      77:      	{vex}	vpdpbusd	ymm3, ymm4, ymm2
      7c:      	vcvtdq2ps	ymm2, ymm3
      80:      	vfmadd231ps	ymm0, ymm1, ymm2 # ymm0 = (ymm1 * ymm2) + ymm0
      85:      	add	r10, 0x22
      89:      	cmp	rcx, r10
      8c:      	jne	0x40 <upstream_vnni+0x40>
      8e:      	mov	ecx, r8d
      91:      	jmp	0x99 <upstream_vnni+0x99>
      93:      	xor	ecx, ecx
      95:      	vxorps	xmm0, xmm0, xmm0
      99:      	vextractf128	xmm1, ymm0, 0x1
      9f:      	vaddps	xmm0, xmm1, xmm0
      a3:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
      a8:      	vaddps	xmm0, xmm0, xmm1
      ac:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
      b0:      	vaddss	xmm0, xmm0, xmm1
      b4:      	cmp	ecx, r8d
      b7:      	jge	0x151 <upstream_vnni+0x151>
      bd:      	mov	r10d, ecx
      c0:      	mov	r11, r10
      c3:      	shl	r11, 0x5
      c7:      	lea	r10, [r11 + 2*r10]
      cb:      	add	r10, 0x2
      cf:      	lea	r11, [rip]              # 0xd6 <upstream_vnni+0xd6>
      d6:      	nop	word ptr cs:[rax + rax]
      e0:      	vpmovsxbw	ymm1, xmmword ptr [r9 + r10 + 0x10]
      e7:      	vpmovsxbw	ymm2, xmmword ptr [r9 + r10]
      ed:      	vpmovsxbw	ymm3, xmmword ptr [rax + r10 + 0x10]
      f4:      	vpmovsxbw	ymm4, xmmword ptr [rax + r10]
      fa:      	vpmaddwd	ymm1, ymm3, ymm1
      fe:      	vpmaddwd	ymm2, ymm4, ymm2
     102:      	vpaddd	ymm1, ymm2, ymm1
     106:      	vextracti128	xmm2, ymm1, 0x1
     10c:      	vpaddd	xmm1, xmm1, xmm2
     110:      	vpshufd	xmm2, xmm1, 0xee        # xmm2 = xmm1[2,3,2,3]
     115:      	vpaddd	xmm1, xmm1, xmm2
     119:      	vpshufd	xmm2, xmm1, 0x55        # xmm2 = xmm1[1,1,1,1]
     11e:      	vpaddd	xmm1, xmm1, xmm2
     122:      	vcvtdq2ps	xmm1, xmm1
     126:      	movzx	esi, word ptr [r9 + r10 - 0x2]
     12c:      	vmovss	xmm2, dword ptr [r11 + 4*rsi]
     132:      	movzx	esi, word ptr [rax + r10 - 0x2]
     138:      	vmulss	xmm2, xmm2, dword ptr [r11 + 4*rsi]
     13e:      	vmulss	xmm1, xmm2, xmm1
     142:      	vaddss	xmm0, xmm0, xmm1
     146:      	add	r10, 0x22
     14a:      	inc	ecx
     14c:      	cmp	r8d, ecx
     14f:      	jg	0xe0 <upstream_vnni+0xe0>
     151:      	vmovss	dword ptr [rdx], xmm0
     155:      	pop	rsi
     156:      	vzeroupper
     159:      	ret
