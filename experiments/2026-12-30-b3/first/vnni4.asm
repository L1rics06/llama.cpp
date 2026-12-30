<vnni4>:
       0:      	push	r15
       2:      	push	r14
       4:      	push	r12
       6:      	push	rsi
       7:      	push	rdi
       8:      	push	rbx
       9:      	sub	rsp, 0x38
       d:      	vmovdqa	xmmword ptr [rsp + 0x20], xmm8
      13:      	vmovdqa	xmmword ptr [rsp + 0x10], xmm7
      19:      	vmovaps	xmmword ptr [rsp], xmm6
      1e:      	mov	eax, dword ptr [rsp + 0x90]
      25:      	test	eax, eax
      27:      	jle	0x233 <vnni4+0x233>
      2d:      	mov	r10d, eax
      30:      	mov	r11, r10
      33:      	shl	r11, 0x5
      37:      	lea	r11, [r11 + 2*r10]
      3b:      	xor	esi, esi
      3d:      	vpbroadcastb	ymm0, byte ptr [rip] # 0x46 <vnni4+0x46>
      46:      	nop	word ptr cs:[rax + rax]
      50:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
      56:      	vpmovmskb	edi, ymm1
      5a:      	test	edi, edi
      5c:      	jne	0x241 <vnni4+0x241>
      62:      	add	rsi, 0x22
      66:      	cmp	r11, rsi
      69:      	jne	0x50 <vnni4+0x50>
      6b:      	cmp	r9d, 0x4
      6f:      	jl	0x239 <vnni4+0x239>
      75:      	lea	esi, [r9 - 0x4]
      79:      	mov	rdi, r10
      7c:      	shl	rdi, 0x7
      80:      	lea	rdi, [rdi + 8*r10]
      84:      	xor	r10d, r10d
      87:      	mov	rbx, rcx
      8a:      	nop	word ptr [rax + rax]
      90:      	xor	r14d, r14d
      93:      	vpxor	xmm0, xmm0, xmm0
      97:      	vpxor	xmm1, xmm1, xmm1
      9b:      	vxorps	xmm2, xmm2, xmm2
      9f:      	vxorps	xmm3, xmm3, xmm3
      a3:      	nop	word ptr cs:[rax + rax]
      b0:      	vpbroadcastw	xmm4, word ptr [rdx + r14]
      b6:      	vmovdqu	ymm5, ymmword ptr [rdx + r14 + 0x2]
      bd:      	vcvtph2ps	ymm4, xmm4
      c2:      	vmovdqu	ymm6, ymmword ptr [rbx + r14 + 0x2]
      c9:      	vpabsb	ymm7, ymm6
      ce:      	vpsignb	ymm6, ymm5, ymm6
      d3:      	vpxor	xmm8, xmm8, xmm8
      d8:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
      dd:      	vpbroadcastw	xmm6, word ptr [rbx + r14]
      e3:      	vcvtph2ps	ymm6, xmm6
      e8:      	lea	r15, [rbx + r14]
      ec:      	vmulps	ymm6, ymm4, ymm6
      f0:      	vcvtdq2ps	ymm7, ymm8
      f5:      	vfmadd231ps	ymm3, ymm6, ymm7 # ymm3 = (ymm6 * ymm7) + ymm3
      fa:      	lea	r12, [r15 + r11]
      fe:      	vmovdqu	ymm6, ymmword ptr [r11 + r15 + 0x2]
     105:      	vpabsb	ymm7, ymm6
     10a:      	vpsignb	ymm6, ymm5, ymm6
     10f:      	vpxor	xmm8, xmm8, xmm8
     114:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     119:      	vpbroadcastw	xmm6, word ptr [r11 + r15]
     11f:      	vcvtph2ps	ymm6, xmm6
     124:      	vmulps	ymm6, ymm4, ymm6
     128:      	vcvtdq2ps	ymm7, ymm8
     12d:      	vfmadd231ps	ymm2, ymm6, ymm7 # ymm2 = (ymm6 * ymm7) + ymm2
     132:      	vmovdqu	ymm6, ymmword ptr [r11 + r12 + 0x2]
     139:      	vpabsb	ymm7, ymm6
     13e:      	vpsignb	ymm6, ymm5, ymm6
     143:      	vpxor	xmm8, xmm8, xmm8
     148:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     14d:      	vpbroadcastw	xmm6, word ptr [r11 + r12]
     153:      	lea	r15, [r12 + r11]
     157:      	vcvtph2ps	ymm6, xmm6
     15c:      	vmulps	ymm6, ymm4, ymm6
     160:      	vcvtdq2ps	ymm7, ymm8
     165:      	vfmadd231ps	ymm1, ymm6, ymm7 # ymm1 = (ymm6 * ymm7) + ymm1
     16a:      	vmovdqu	ymm6, ymmword ptr [r11 + r15 + 0x2]
     171:      	vpabsb	ymm7, ymm6
     176:      	vpsignb	ymm5, ymm5, ymm6
     17b:      	vpxor	xmm6, xmm6, xmm6
     17f:      	vpbroadcastw	xmm8, word ptr [r11 + r15]
     185:      	{vex}	vpdpbusd	ymm6, ymm7, ymm5
     18a:      	vcvtph2ps	ymm5, xmm8
     18f:      	vmulps	ymm4, ymm4, ymm5
     193:      	vcvtdq2ps	ymm5, ymm6
     197:      	vfmadd231ps	ymm0, ymm4, ymm5 # ymm0 = (ymm4 * ymm5) + ymm0
     19c:      	add	r14, 0x22
     1a0:      	cmp	r11, r14
     1a3:      	jne	0xb0 <vnni4+0xb0>
     1a9:      	vextractf128	xmm4, ymm3, 0x1
     1af:      	vaddps	xmm3, xmm3, xmm4
     1b3:      	vshufpd	xmm4, xmm3, xmm3, 0x1   # xmm4 = xmm3[1,0]
     1b8:      	vaddps	xmm3, xmm3, xmm4
     1bc:      	vextractf128	xmm4, ymm2, 0x1
     1c2:      	vaddps	xmm2, xmm2, xmm4
     1c6:      	vshufpd	xmm4, xmm2, xmm2, 0x1   # xmm4 = xmm2[1,0]
     1cb:      	vaddps	xmm2, xmm2, xmm4
     1cf:      	vextractf128	xmm4, ymm1, 0x1
     1d5:      	vaddps	xmm1, xmm1, xmm4
     1d9:      	vshufpd	xmm4, xmm1, xmm1, 0x1   # xmm4 = xmm1[1,0]
     1de:      	vaddps	xmm1, xmm1, xmm4
     1e2:      	vextractf128	xmm4, ymm0, 0x1
     1e8:      	vaddps	xmm0, xmm0, xmm4
     1ec:      	vshufpd	xmm4, xmm0, xmm0, 0x1   # xmm4 = xmm0[1,0]
     1f1:      	vaddps	xmm0, xmm0, xmm4
     1f5:      	vunpcklps	xmm4, xmm3, xmm2 # xmm4 = xmm3[0],xmm2[0],xmm3[1],xmm2[1]
     1f9:      	vmovlhps	xmm4, xmm4, xmm1        # xmm4 = xmm4[0],xmm1[0]
     1fd:      	vinsertps	xmm4, xmm4, xmm0, 0x30 # xmm4 = xmm4[0,1,2],xmm0[0]
     203:      	vinsertps	xmm2, xmm2, xmm3, 0x4c # xmm2 = xmm3[1],xmm2[1],zero,zero
     209:      	vshufps	xmm1, xmm2, xmm1, 0xd4  # xmm1 = xmm2[0,1],xmm1[1,3]
     20e:      	vinsertps	xmm0, xmm1, xmm0, 0x70 # xmm0 = xmm1[0,1,2],xmm0[1]
     214:      	vaddps	xmm0, xmm4, xmm0
     218:      	vmovups	xmmword ptr [r8 + 4*r10], xmm0
     21e:      	add	r10, 0x4
     222:      	add	rbx, rdi
     225:      	cmp	r10, rsi
     228:      	jbe	0x90 <vnni4+0x90>
     22e:      	jmp	0x2f0 <vnni4+0x2f0>
     233:      	cmp	r9d, 0x4
     237:      	jge	0x267 <vnni4+0x267>
     239:      	xor	r10d, r10d
     23c:      	jmp	0x2f0 <vnni4+0x2f0>
     241:      	vmovaps	xmm6, xmmword ptr [rsp]
     246:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     24c:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     252:      	add	rsp, 0x38
     256:      	pop	rbx
     257:      	pop	rdi
     258:      	pop	rsi
     259:      	pop	r12
     25b:      	pop	r14
     25d:      	pop	r15
     25f:      	vzeroupper
     262:      	jmp	0x267 <vnni4+0x267>
     267:      	lea	r10d, [r9 - 0x4]
     26b:      	mov	esi, r10d
     26e:      	shr	esi, 0x2
     271:      	inc	esi
     273:      	mov	r11d, esi
     276:      	and	r11d, 0x7
     27a:      	cmp	r10d, 0x1c
     27e:      	jae	0x285 <vnni4+0x285>
     280:      	xor	r10d, r10d
     283:      	jmp	0x2ca <vnni4+0x2ca>
     285:      	lea	rdi, [r8 + 0x70]
     289:      	shl	rsi, 0x2
     28d:      	and	rsi, -0x20
     291:      	xor	r10d, r10d
     294:      	vpxor	xmm0, xmm0, xmm0
     298:      	nop	dword ptr [rax + rax]
     2a0:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     2a7:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     2ae:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     2b5:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     2bc:      	add	r10, 0x20
     2c0:      	cmp	rsi, r10
     2c3:      	jne	0x2a0 <vnni4+0x2a0>
     2c5:      	test	r11, r11
     2c8:      	je	0x2f0 <vnni4+0x2f0>
     2ca:      	shl	r11d, 0x2
     2ce:      	vpxor	xmm0, xmm0, xmm0
     2d2:      	nop	word ptr cs:[rax + rax]
     2e0:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     2e6:      	add	r10, 0x4
     2ea:      	add	r11, -0x4
     2ee:      	jne	0x2e0 <vnni4+0x2e0>
     2f0:      	cmp	r10d, r9d
     2f3:      	jge	0x3bd <vnni4+0x3bd>
     2f9:      	mov	r11d, r10d
     2fc:      	test	eax, eax
     2fe:      	jle	0x3df <vnni4+0x3df>
     304:      	mov	r9d, r9d
     307:      	mov	eax, eax
     309:      	mov	r10, rax
     30c:      	shl	r10, 0x5
     310:      	lea	rax, [r10 + 2*rax]
     314:      	mov	r10, rax
     317:      	imul	r10, r11
     31b:      	add	rcx, r10
     31e:      	add	rcx, 0x2
     322:      	nop	word ptr cs:[rax + rax]
     330:      	xor	r10d, r10d
     333:      	vpxor	xmm0, xmm0, xmm0
     337:      	nop	word ptr [rax + rax]
     340:      	vpbroadcastw	xmm1, word ptr [rdx + r10]
     346:      	vcvtph2ps	ymm1, xmm1
     34b:      	vmovdqu	ymm2, ymmword ptr [rdx + r10 + 0x2]
     352:      	vmovdqu	ymm3, ymmword ptr [rcx + r10]
     358:      	vpabsb	ymm4, ymm3
     35d:      	vpsignb	ymm2, ymm2, ymm3
     362:      	vpxor	xmm3, xmm3, xmm3
     366:      	vpbroadcastw	xmm5, word ptr [rcx + r10 - 0x2]
     36d:      	{vex}	vpdpbusd	ymm3, ymm4, ymm2
     372:      	vcvtph2ps	ymm2, xmm5
     377:      	vmulps	ymm1, ymm1, ymm2
     37b:      	vcvtdq2ps	ymm2, ymm3
     37f:      	vfmadd231ps	ymm0, ymm1, ymm2 # ymm0 = (ymm1 * ymm2) + ymm0
     384:      	add	r10, 0x22
     388:      	cmp	rax, r10
     38b:      	jne	0x340 <vnni4+0x340>
     38d:      	vextractf128	xmm1, ymm0, 0x1
     393:      	vaddps	xmm0, xmm0, xmm1
     397:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     39c:      	vaddps	xmm0, xmm0, xmm1
     3a0:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     3a4:      	vaddss	xmm0, xmm0, xmm1
     3a8:      	vmovss	dword ptr [r8 + 4*r11], xmm0
     3ae:      	inc	r11
     3b1:      	add	rcx, rax
     3b4:      	cmp	r11, r9
     3b7:      	jne	0x330 <vnni4+0x330>
     3bd:      	vmovaps	xmm6, xmmword ptr [rsp]
     3c2:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     3c8:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     3ce:      	add	rsp, 0x38
     3d2:      	pop	rbx
     3d3:      	pop	rdi
     3d4:      	pop	rsi
     3d5:      	pop	r12
     3d7:      	pop	r14
     3d9:      	pop	r15
     3db:      	vzeroupper
     3de:      	ret
     3df:      	lea	rcx, [r8 + 4*r11]
     3e3:      	not	r10d
     3e6:      	add	r9d, r10d
     3e9:      	lea	r8, [4*r9 + 0x4]
     3f1:      	xor	edx, edx
     3f3:      	vmovaps	xmm6, xmmword ptr [rsp]
     3f8:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     3fe:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     404:      	add	rsp, 0x38
     408:      	pop	rbx
     409:      	pop	rdi
     40a:      	pop	rsi
     40b:      	pop	r12
     40d:      	pop	r14
     40f:      	pop	r15
     411:      	vzeroupper
     414:      	jmp	0x419 <vnni4+0x419>
