# Mono/Xenon: runtime confirmado para Xbox 360

## Resultado da verificação no código-fonte

O branch `xenon` de `xenosworks/mono-xenon` está seis commits à frente de `main` e contém alterações específicas para o SDK xsdk. Não é apenas um repositório genérico do Mono:

- `docs/README-xsdk.md` documenta explicitamente Mono no Xbox 360.
- `xsdk/build.sh` compila o runtime para `powerpc-xsdk-elf`.
- O resultado é `libmonosgen-2.0.a`, uma biblioteca estática que um título XEX liga, mais as bibliotecas gerenciadas .NET 4.5 colocadas ao lado do XEX.
- O JIT executa C# no próprio console.
- Há testes de títulos C# (`mono_hello`, ABI, GC e plataforma) em `xsdk/tests`.
- O código adiciona caminhos específicos como `mono/mini/mini-xsdk.c`, `mono/utils/mono-xsdk.c` e `mono/native/pal-xsdk.c`.

Fontes principais:

- https://github.com/xenosworks/mono-xenon/tree/xenon/docs/README-xsdk.md
- https://github.com/xenosworks/mono-xenon/tree/xenon/xsdk/tests
- https://github.com/xenosworks/mono-xenon/compare/main...xenon

## Limites medidos pelo próprio projeto

O README registra medições em console real (2026-11-02): inicialização do domínio Mono em cerca de 264–296 ms; um teste simples termina em aproximadamente 0,45 s desde o início do runtime; a memória livre consumida pelos testes variou de 20,0 MB a 29,5 MB. A compilação JIT no console foi medida como 16–21 vezes mais lenta que no PC em determinados conjuntos de testes.

O projeto declara que não compila AOT, LLVM, Boehm GC, BTLS, crash reporting nem profilers. O JIT usa uma área `.jit` reservada no XEX; o runtime começa com 4 MB e o título precisa dimensioná-la conforme o código executado.

## O que isso resolve no Tattletail

Resolve uma parte real e necessária: existe um caminho de CLR/Mono que executa C# gerenciado em um XEX de Xbox 360. Portanto, a camada C# original do jogo pode ser investigada sem reescrever automaticamente toda a lógica em C++.

## O que isso NÃO resolve

Mono/Xenon não é o Unity Player. O Tattletail depende de APIs gerenciadas `UnityEngine.*` ligadas a funções nativas do motor: ciclo de vida de GameObjects/Components, cenas, física, renderização, áudio, animação, UI e input. O pacote de Mono não fornece o motor nativo Unity 5.5 nem essas implementações.

Além disso, o `output_log.txt` do jogo identifica Unity `5.5.0f3`. O código de referência público da Unity marca propriedades da plataforma Xbox 360 como removidas em versões `>=5.5`: https://github.com/Unity-Technologies/UnityCsReference/blob/master/Editor/Mono/PlayerSettings.bindings.cs. Isso impede tratar o projeto como uma exportação Unity normal para Xbox 360.

## Próximo teste técnico recomendado

1. Construir e executar `mono_hello` no XEX usando exatamente o toolchain xsdk.
2. Criar um `tattletail_probe.xex` mínimo que inicialize Mono e tente abrir `Assembly-CSharp.dll`, registrando referências e falhas de carregamento sem iniciar o jogo.
3. Mapear as chamadas Unity nativas que faltam e só então estimar a camada de compatibilidade necessária.

O primeiro teste prova o runtime; o segundo prova se as assemblies originais do jogo podem ao menos ser carregadas; nenhum deles deve ser confundido com o jogo já funcionando. A meta continua sendo manter os arquivos originais do Tattletail, não criar um jogo substituto.
