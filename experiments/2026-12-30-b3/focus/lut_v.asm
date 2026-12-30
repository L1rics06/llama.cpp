<lut_v>:
       0:      	push	r15
       2:      	push	r14
       4:      	push	r13
       6:      	push	r12
       8:      	push	rsi
       9:      	push	rdi
       a:      	push	rbx
       b:      	sub	rsp, 0x60
       f:      	vmovdqa	xmmword ptr [rsp + 0x50], xmm8
      15:      	vmovdqa	xmmword ptr [rsp + 0x40], xmm7
      1b:      	vmovaps	xmmword ptr [rsp + 0x30], xmm6
      21:      	mov	eax, dword ptr [rsp + 0xc0]
      28:      	test	eax, eax
      2a:      	jle	0x248 <lut_v+0x248>
      30:      	mov	r10d, eax
      33:      	mov	r11, r10
      36:      	shl	r11, 0x5
      3a:      	lea	r11, [r11 + 2*r10]
      3e:      	xor	esi, esi
      40:      	vpbroadcastb	ymm0, byte ptr [rip] # 0x49 <lut_v+0x49>
      49:      	nop	dword ptr [rax]
      50:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
      56:      	vpmovmskb	edi, ymm1
      5a:      	test	edi, edi
      5c:      	jne	0x256 <lut_v+0x256>
      62:      	add	rsi, 0x22
      66:      	cmp	r11, rsi
      69:      	jne	0x50 <lut_v+0x50>
      6b:      	cmp	r9d, 0x4
      6f:      	jl	0x24e <lut_v+0x24e>
      75:      	lea	r11d, [r9 - 0x4]
      79:      	lea	rsi, [rcx + 0x2]
      7d:      	mov	rdi, r10
      80:      	shl	rdi, 0x7
      84:      	lea	rdi, [rdi + 8*r10]
      88:      	mov	rbx, r10
      8b:      	shl	rbx, 0x5
      8f:      	lea	rbx, [rbx + 2*r10]
      93:      	xor	r10d, r10d
      96:      	lea	r14, [rip]              # 0x9d <lut_v+0x9d>
      9d:      	nop	dword ptr [rax]
      a0:      	xor	r15d, r15d
      a3:      	vpxor	xmm0, xmm0, xmm0
      a7:      	vpxor	xmm1, xmm1, xmm1
      ab:      	vxorps	xmm2, xmm2, xmm2
      af:      	vxorps	xmm3, xmm3, xmm3
      b3:      	nop	word ptr cs:[rax + rax]
      c0:      	vmovdqu	ymm5, ymmword ptr [rdx + r15 + 0x2]
      c7:      	movzx	r12d, word ptr [rdx + r15]
      cc:      	vmovss	xmm4, dword ptr [r14 + 4*r12]
      d2:      	lea	r12, [rsi + r15]
      d6:      	vmovdqu	ymm6, ymmword ptr [rsi + r15]
      dc:      	vpabsb	ymm7, ymm6
      e1:      	vpsignb	ymm6, ymm5, ymm6
      e6:      	vpxor	xmm8, xmm8, xmm8
      eb:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
      f0:      	movzx	r13d, word ptr [rsi + r15 - 0x2]
      f6:      	vmulss	xmm6, xmm4, dword ptr [r14 + 4*r13]
      fc:      	vbroadcastss	ymm6, xmm6
     101:      	vcvtdq2ps	ymm7, ymm8
     106:      	vfmadd231ps	ymm3, ymm6, ymm7 # ymm3 = (ymm6 * ymm7) + ymm3
     10b:      	lea	r13, [r12 + rbx]
     10f:      	vmovdqu	ymm6, ymmword ptr [rbx + r12]
     115:      	vpabsb	ymm7, ymm6
     11a:      	vpsignb	ymm6, ymm5, ymm6
     11f:      	vpxor	xmm8, xmm8, xmm8
     124:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     129:      	movzx	r12d, word ptr [rbx + r12 - 0x2]
     12f:      	vmulss	xmm6, xmm4, dword ptr [r14 + 4*r12]
     135:      	vbroadcastss	ymm6, xmm6
     13a:      	vcvtdq2ps	ymm7, ymm8
     13f:      	vfmadd231ps	ymm2, ymm6, ymm7 # ymm2 = (ymm6 * ymm7) + ymm2
     144:      	lea	r12, [r13 + rbx]
     149:      	vmovdqu	ymm6, ymmword ptr [rbx + r13]
     14f:      	vpabsb	ymm7, ymm6
     154:      	vpsignb	ymm6, ymm5, ymm6
     159:      	vpxor	xmm8, xmm8, xmm8
     15e:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     163:      	movzx	r13d, word ptr [rbx + r13 - 0x2]
     169:      	vmulss	xmm6, xmm4, dword ptr [r14 + 4*r13]
     16f:      	vbroadcastss	ymm6, xmm6
     174:      	vcvtdq2ps	ymm7, ymm8
     179:      	vfmadd231ps	ymm1, ymm6, ymm7 # ymm1 = (ymm6 * ymm7) + ymm1
     17e:      	vmovdqu	ymm6, ymmword ptr [rbx + r12]
     184:      	vpabsb	ymm7, ymm6
     189:      	vpsignb	ymm5, ymm5, ymm6
     18e:      	vpxor	xmm6, xmm6, xmm6
     192:      	{vex}	vpdpbusd	ymm6, ymm7, ymm5
     197:      	movzx	r12d, word ptr [rbx + r12 - 0x2]
     19d:      	vmulss	xmm4, xmm4, dword ptr [r14 + 4*r12]
     1a3:      	vbroadcastss	ymm4, xmm4
     1a8:      	vcvtdq2ps	ymm5, ymm6
     1ac:      	vfmadd231ps	ymm0, ymm4, ymm5 # ymm0 = (ymm4 * ymm5) + ymm0
     1b1:      	add	r15, 0x22
     1b5:      	cmp	rbx, r15
     1b8:      	jne	0xc0 <lut_v+0xc0>
     1be:      	vextractf128	xmm4, ymm3, 0x1
     1c4:      	vaddps	xmm3, xmm3, xmm4
     1c8:      	vshufpd	xmm4, xmm3, xmm3, 0x1   # xmm4 = xmm3[1,0]
     1cd:      	vaddps	xmm3, xmm3, xmm4
     1d1:      	vextractf128	xmm4, ymm2, 0x1
     1d7:      	vaddps	xmm2, xmm2, xmm4
     1db:      	vshufpd	xmm4, xmm2, xmm2, 0x1   # xmm4 = xmm2[1,0]
     1e0:      	vaddps	xmm2, xmm2, xmm4
     1e4:      	vextractf128	xmm4, ymm1, 0x1
     1ea:      	vaddps	xmm1, xmm1, xmm4
     1ee:      	vshufpd	xmm4, xmm1, xmm1, 0x1   # xmm4 = xmm1[1,0]
     1f3:      	vaddps	xmm1, xmm1, xmm4
     1f7:      	vextractf128	xmm4, ymm0, 0x1
     1fd:      	vaddps	xmm0, xmm0, xmm4
     201:      	vshufpd	xmm4, xmm0, xmm0, 0x1   # xmm4 = xmm0[1,0]
     206:      	vaddps	xmm0, xmm0, xmm4
     20a:      	vunpcklps	xmm4, xmm3, xmm2 # xmm4 = xmm3[0],xmm2[0],xmm3[1],xmm2[1]
     20e:      	vmovlhps	xmm4, xmm4, xmm1        # xmm4 = xmm4[0],xmm1[0]
     212:      	vinsertps	xmm4, xmm4, xmm0, 0x30 # xmm4 = xmm4[0,1,2],xmm0[0]
     218:      	vinsertps	xmm2, xmm2, xmm3, 0x4c # xmm2 = xmm3[1],xmm2[1],zero,zero
     21e:      	vshufps	xmm1, xmm2, xmm1, 0xd4  # xmm1 = xmm2[0,1],xmm1[1,3]
     223:      	vinsertps	xmm0, xmm1, xmm0, 0x70 # xmm0 = xmm1[0,1,2],xmm0[1]
     229:      	vaddps	xmm0, xmm4, xmm0
     22d:      	vmovups	xmmword ptr [r8 + 4*r10], xmm0
     233:      	add	r10, 0x4
     237:      	add	rsi, rdi
     23a:      	cmp	r10, r11
     23d:      	jbe	0xa0 <lut_v+0xa0>
     243:      	jmp	0x300 <lut_v+0x300>
     248:      	cmp	r9d, 0x4
     24c:      	jge	0x27f <lut_v+0x27f>
     24e:      	xor	r10d, r10d
     251:      	jmp	0x300 <lut_v+0x300>
     256:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     25c:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     262:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     268:      	add	rsp, 0x60
     26c:      	pop	rbx
     26d:      	pop	rdi
     26e:      	pop	rsi
     26f:      	pop	r12
     271:      	pop	r13
     273:      	pop	r14
     275:      	pop	r15
     277:      	vzeroupper
     27a:      	jmp	0x27f <lut_v+0x27f>
     27f:      	lea	r10d, [r9 - 0x4]
     283:      	mov	esi, r10d
     286:      	shr	esi, 0x2
     289:      	inc	esi
     28b:      	mov	r11d, esi
     28e:      	and	r11d, 0x7
     292:      	cmp	r10d, 0x1c
     296:      	jae	0x29d <lut_v+0x29d>
     298:      	xor	r10d, r10d
     29b:      	jmp	0x2da <lut_v+0x2da>
     29d:      	lea	rdi, [r8 + 0x70]
     2a1:      	shl	rsi, 0x2
     2a5:      	and	rsi, -0x20
     2a9:      	xor	r10d, r10d
     2ac:      	vpxor	xmm0, xmm0, xmm0
     2b0:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     2b7:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     2be:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     2c5:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     2cc:      	add	r10, 0x20
     2d0:      	cmp	rsi, r10
     2d3:      	jne	0x2b0 <lut_v+0x2b0>
     2d5:      	test	r11, r11
     2d8:      	je	0x300 <lut_v+0x300>
     2da:      	shl	r11d, 0x2
     2de:      	vpxor	xmm0, xmm0, xmm0
     2e2:      	nop	word ptr cs:[rax + rax]
     2f0:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     2f6:      	add	r10, 0x4
     2fa:      	add	r11, -0x4
     2fe:      	jne	0x2f0 <lut_v+0x2f0>
     300:      	sub	r9d, r10d
     303:      	jle	0x32d <lut_v+0x32d>
     305:      	mov	r11d, r10d
     308:      	lea	r8, [r8 + 4*r11]
     30c:      	imul	r10d, eax
     310:      	movsxd	r10, r10d
     313:      	mov	r11, r10
     316:      	shl	r11, 0x5
     31a:      	lea	r10, [r11 + 2*r10]
     31e:      	add	rcx, r10
     321:      	mov	dword ptr [rsp + 0x20], eax
     325:      	vzeroupper
     328:      	call	0x32d <lut_v+0x32d>
     32d:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     333:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     339:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     33f:      	add	rsp, 0x60
     343:      	pop	rbx
     344:      	pop	rdi
     345:      	pop	rsi
     346:      	pop	r12
     348:      	pop	r13
     34a:      	pop	r14
     34c:      	pop	r15
     34e:      	vzeroupper
     351:      	ret
     352:      	nop	word ptr cs:[rax + rax]
