<lut4>:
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
      21:      	mov	r11d, dword ptr [rsp + 0xc0]
      29:      	test	r11d, r11d
      2c:      	jle	0x242 <lut4+0x242>
      32:      	mov	eax, r11d
      35:      	mov	r10, rax
      38:      	shl	r10, 0x5
      3c:      	lea	r10, [r10 + 2*rax]
      40:      	xor	esi, esi
      42:      	vpbroadcastb	ymm0, byte ptr [rip] # 0x4b <lut4+0x4b>
      4b:      	nop	dword ptr [rax + rax]
      50:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
      56:      	vpmovmskb	edi, ymm1
      5a:      	test	edi, edi
      5c:      	jne	0x24f <lut4+0x24f>
      62:      	add	rsi, 0x22
      66:      	cmp	r10, rsi
      69:      	jne	0x50 <lut4+0x50>
      6b:      	cmp	r9d, 0x4
      6f:      	jl	0x248 <lut4+0x248>
      75:      	lea	esi, [r9 - 0x4]
      79:      	lea	rdi, [rcx + 0x2]
      7d:      	mov	rbx, rax
      80:      	shl	rbx, 0x7
      84:      	lea	rbx, [rbx + 8*rax]
      88:      	xor	eax, eax
      8a:      	lea	r14, [rip]              # 0x91 <lut4+0x91>
      91:      	vpbroadcastw	ymm0, word ptr [rip + 0x2] # 0x9c <lut4+0x9c>
      9a:      	nop	word ptr [rax + rax]
      a0:      	vpxor	xmm1, xmm1, xmm1
      a4:      	xor	r15d, r15d
      a7:      	vxorps	xmm2, xmm2, xmm2
      ab:      	vxorps	xmm3, xmm3, xmm3
      af:      	vxorps	xmm4, xmm4, xmm4
      b3:      	nop	word ptr cs:[rax + rax]
      c0:      	vmovdqu	ymm6, ymmword ptr [rdx + r15 + 0x2]
      c7:      	movzx	r12d, word ptr [rdx + r15]
      cc:      	vmovss	xmm5, dword ptr [r14 + 4*r12]
      d2:      	lea	r12, [rdi + r15]
      d6:      	vmovdqu	ymm7, ymmword ptr [rdi + r15]
      dc:      	vpabsb	ymm8, ymm7
      e1:      	vpsignb	ymm7, ymm6, ymm7
      e6:      	vpmaddubsw	ymm7, ymm8, ymm7
      eb:      	vpmaddwd	ymm7, ymm7, ymm0
      ef:      	movzx	r13d, word ptr [rdi + r15 - 0x2]
      f5:      	vmulss	xmm8, xmm5, dword ptr [r14 + 4*r13]
      fb:      	vbroadcastss	ymm8, xmm8
     100:      	vcvtdq2ps	ymm7, ymm7
     104:      	vfmadd231ps	ymm4, ymm8, ymm7 # ymm4 = (ymm8 * ymm7) + ymm4
     109:      	lea	r13, [r12 + r10]
     10d:      	vmovdqu	ymm7, ymmword ptr [r10 + r12]
     113:      	vpabsb	ymm8, ymm7
     118:      	vpsignb	ymm7, ymm6, ymm7
     11d:      	vpmaddubsw	ymm7, ymm8, ymm7
     122:      	vpmaddwd	ymm7, ymm7, ymm0
     126:      	movzx	r12d, word ptr [r10 + r12 - 0x2]
     12c:      	vmulss	xmm8, xmm5, dword ptr [r14 + 4*r12]
     132:      	vbroadcastss	ymm8, xmm8
     137:      	vcvtdq2ps	ymm7, ymm7
     13b:      	vfmadd231ps	ymm3, ymm8, ymm7 # ymm3 = (ymm8 * ymm7) + ymm3
     140:      	lea	r12, [r13 + r10]
     145:      	vmovdqu	ymm7, ymmword ptr [r10 + r13]
     14b:      	vpabsb	ymm8, ymm7
     150:      	vpsignb	ymm7, ymm6, ymm7
     155:      	vpmaddubsw	ymm7, ymm8, ymm7
     15a:      	vpmaddwd	ymm7, ymm7, ymm0
     15e:      	movzx	r13d, word ptr [r10 + r13 - 0x2]
     164:      	vmulss	xmm8, xmm5, dword ptr [r14 + 4*r13]
     16a:      	vbroadcastss	ymm8, xmm8
     16f:      	vcvtdq2ps	ymm7, ymm7
     173:      	vfmadd231ps	ymm2, ymm8, ymm7 # ymm2 = (ymm8 * ymm7) + ymm2
     178:      	vmovdqu	ymm7, ymmword ptr [r10 + r12]
     17e:      	vpabsb	ymm8, ymm7
     183:      	vpsignb	ymm6, ymm6, ymm7
     188:      	vpmaddubsw	ymm6, ymm8, ymm6
     18d:      	vpmaddwd	ymm6, ymm6, ymm0
     191:      	movzx	r12d, word ptr [r10 + r12 - 0x2]
     197:      	vmulss	xmm5, xmm5, dword ptr [r14 + 4*r12]
     19d:      	vbroadcastss	ymm5, xmm5
     1a2:      	vcvtdq2ps	ymm6, ymm6
     1a6:      	vfmadd231ps	ymm1, ymm5, ymm6 # ymm1 = (ymm5 * ymm6) + ymm1
     1ab:      	add	r15, 0x22
     1af:      	cmp	r10, r15
     1b2:      	jne	0xc0 <lut4+0xc0>
     1b8:      	vextractf128	xmm5, ymm4, 0x1
     1be:      	vaddps	xmm4, xmm4, xmm5
     1c2:      	vshufpd	xmm5, xmm4, xmm4, 0x1   # xmm5 = xmm4[1,0]
     1c7:      	vaddps	xmm4, xmm4, xmm5
     1cb:      	vextractf128	xmm5, ymm3, 0x1
     1d1:      	vaddps	xmm3, xmm3, xmm5
     1d5:      	vshufpd	xmm5, xmm3, xmm3, 0x1   # xmm5 = xmm3[1,0]
     1da:      	vaddps	xmm3, xmm3, xmm5
     1de:      	vextractf128	xmm5, ymm2, 0x1
     1e4:      	vaddps	xmm2, xmm2, xmm5
     1e8:      	vshufpd	xmm5, xmm2, xmm2, 0x1   # xmm5 = xmm2[1,0]
     1ed:      	vaddps	xmm2, xmm2, xmm5
     1f1:      	vextractf128	xmm5, ymm1, 0x1
     1f7:      	vaddps	xmm1, xmm1, xmm5
     1fb:      	vshufpd	xmm5, xmm1, xmm1, 0x1   # xmm5 = xmm1[1,0]
     200:      	vaddps	xmm1, xmm1, xmm5
     204:      	vunpcklps	xmm5, xmm4, xmm3 # xmm5 = xmm4[0],xmm3[0],xmm4[1],xmm3[1]
     208:      	vmovlhps	xmm5, xmm5, xmm2        # xmm5 = xmm5[0],xmm2[0]
     20c:      	vinsertps	xmm5, xmm5, xmm1, 0x30 # xmm5 = xmm5[0,1,2],xmm1[0]
     212:      	vinsertps	xmm3, xmm3, xmm4, 0x4c # xmm3 = xmm4[1],xmm3[1],zero,zero
     218:      	vshufps	xmm2, xmm3, xmm2, 0xd4  # xmm2 = xmm3[0,1],xmm2[1,3]
     21d:      	vinsertps	xmm1, xmm2, xmm1, 0x70 # xmm1 = xmm2[0,1,2],xmm1[1]
     223:      	vaddps	xmm1, xmm5, xmm1
     227:      	vmovups	xmmword ptr [r8 + 4*rax], xmm1
     22d:      	add	rax, 0x4
     231:      	add	rdi, rbx
     234:      	cmp	rax, rsi
     237:      	jbe	0xa0 <lut4+0xa0>
     23d:      	jmp	0x2f0 <lut4+0x2f0>
     242:      	cmp	r9d, 0x4
     246:      	jge	0x278 <lut4+0x278>
     248:      	xor	eax, eax
     24a:      	jmp	0x2f0 <lut4+0x2f0>
     24f:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     255:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     25b:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     261:      	add	rsp, 0x60
     265:      	pop	rbx
     266:      	pop	rdi
     267:      	pop	rsi
     268:      	pop	r12
     26a:      	pop	r13
     26c:      	pop	r14
     26e:      	pop	r15
     270:      	vzeroupper
     273:      	jmp	0x278 <lut4+0x278>
     278:      	lea	eax, [r9 - 0x4]
     27c:      	mov	esi, eax
     27e:      	shr	esi, 0x2
     281:      	inc	esi
     283:      	mov	r10d, esi
     286:      	and	r10d, 0x7
     28a:      	cmp	eax, 0x1c
     28d:      	jae	0x293 <lut4+0x293>
     28f:      	xor	eax, eax
     291:      	jmp	0x2d6 <lut4+0x2d6>
     293:      	lea	rdi, [r8 + 0x70]
     297:      	shl	rsi, 0x2
     29b:      	and	rsi, -0x20
     29f:      	xor	eax, eax
     2a1:      	vpxor	xmm0, xmm0, xmm0
     2a5:      	nop	word ptr cs:[rax + rax]
     2b0:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x70], ymm0
     2b6:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x50], ymm0
     2bc:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x30], ymm0
     2c2:      	vmovdqu	ymmword ptr [rdi + 4*rax - 0x10], ymm0
     2c8:      	add	rax, 0x20
     2cc:      	cmp	rsi, rax
     2cf:      	jne	0x2b0 <lut4+0x2b0>
     2d1:      	test	r10, r10
     2d4:      	je	0x2f0 <lut4+0x2f0>
     2d6:      	shl	r10d, 0x2
     2da:      	vpxor	xmm0, xmm0, xmm0
     2de:      	nop
     2e0:      	vmovdqu	xmmword ptr [r8 + 4*rax], xmm0
     2e6:      	add	rax, 0x4
     2ea:      	add	r10, -0x4
     2ee:      	jne	0x2e0 <lut4+0x2e0>
     2f0:      	sub	r9d, eax
     2f3:      	jle	0x457 <lut4+0x457>
     2f9:      	mov	r10d, eax
     2fc:      	lea	r10, [r8 + 4*r10]
     300:      	test	r11d, r11d
     303:      	jle	0x40f <lut4+0x40f>
     309:      	imul	eax, r11d
     30d:      	cdqe
     30f:      	mov	r8, rax
     312:      	shl	r8, 0x5
     316:      	lea	rsi, [r8 + 2*rax]
     31a:      	lea	rax, [rcx + rsi]
     31e:      	mov	r8d, r11d
     321:      	mov	rdi, r8
     324:      	shl	rdi, 0x5
     328:      	lea	r8, [rdi + 2*r8]
     32c:      	xor	edi, edi
     32e:      	vpbroadcastb	ymm0, byte ptr [rip] # 0x337 <lut4+0x337>
     337:      	nop	word ptr [rax + rax]
     340:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rdi + 0x2]
     346:      	vpmovmskb	ebx, ymm1
     34a:      	test	ebx, ebx
     34c:      	jne	0x444 <lut4+0x444>
     352:      	add	rdi, 0x22
     356:      	cmp	r8, rdi
     359:      	jne	0x340 <lut4+0x340>
     35b:      	mov	eax, r9d
     35e:      	add	rcx, rsi
     361:      	add	rcx, 0x2
     365:      	xor	r9d, r9d
     368:      	vpbroadcastw	ymm0, word ptr [rip + 0x2] # 0x373 <lut4+0x373>
     371:      	nop	word ptr cs:[rax + rax]
     380:      	vpxor	xmm1, xmm1, xmm1
     384:      	xor	r11d, r11d
     387:      	nop	word ptr [rax + rax]
     390:      	vmovdqu	ymm2, ymmword ptr [rdx + r11 + 0x2]
     397:      	vpbroadcastw	xmm3, word ptr [rdx + r11]
     39d:      	vcvtph2ps	ymm3, xmm3
     3a2:      	vmovdqu	ymm4, ymmword ptr [rcx + r11]
     3a8:      	vpabsb	ymm5, ymm4
     3ad:      	vpsignb	ymm2, ymm2, ymm4
     3b2:      	vpmaddubsw	ymm2, ymm5, ymm2
     3b7:      	vpbroadcastw	xmm4, word ptr [rcx + r11 - 0x2]
     3be:      	vpmaddwd	ymm2, ymm2, ymm0
     3c2:      	vcvtph2ps	ymm4, xmm4
     3c7:      	vmulps	ymm3, ymm3, ymm4
     3cb:      	vcvtdq2ps	ymm2, ymm2
     3cf:      	vfmadd231ps	ymm1, ymm3, ymm2 # ymm1 = (ymm3 * ymm2) + ymm1
     3d4:      	add	r11, 0x22
     3d8:      	cmp	r8, r11
     3db:      	jne	0x390 <lut4+0x390>
     3dd:      	vextractf128	xmm2, ymm1, 0x1
     3e3:      	vaddps	xmm1, xmm1, xmm2
     3e7:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     3ec:      	vaddps	xmm1, xmm1, xmm2
     3f0:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     3f4:      	vaddss	xmm1, xmm1, xmm2
     3f8:      	vmovss	dword ptr [r10 + 4*r9], xmm1
     3fe:      	inc	r9
     401:      	add	rcx, r8
     404:      	cmp	r9, rax
     407:      	jne	0x380 <lut4+0x380>
     40d:      	jmp	0x457 <lut4+0x457>
     40f:      	mov	r8d, r9d
     412:      	shl	r8, 0x2
     416:      	mov	rcx, r10
     419:      	xor	edx, edx
     41b:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     421:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     427:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     42d:      	add	rsp, 0x60
     431:      	pop	rbx
     432:      	pop	rdi
     433:      	pop	rsi
     434:      	pop	r12
     436:      	pop	r13
     438:      	pop	r14
     43a:      	pop	r15
     43c:      	vzeroupper
     43f:      	jmp	0x444 <lut4+0x444>
     444:      	mov	dword ptr [rsp + 0x20], r11d
     449:      	mov	rcx, rax
     44c:      	mov	r8, r10
     44f:      	vzeroupper
     452:      	call	0x457 <lut4+0x457>
     457:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     45d:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     463:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     469:      	add	rsp, 0x60
     46d:      	pop	rbx
     46e:      	pop	rdi
     46f:      	pop	rsi
     470:      	pop	r12
     472:      	pop	r13
     474:      	pop	r14
     476:      	pop	r15
     478:      	vzeroupper
     47b:      	ret
     47c:      	nop	dword ptr [rax]
