# Gate técnico: Unity 5.5 e Xbox 360

## Evidências do pacote original

O `tattletailWindows_Data.zip` fornecido contém `output_log.txt`, que registra `Initialize engine version: 5.5.0f3`. O log também confirma que o jogo carrega `UnityEngine.dll`, `Assembly-CSharp-firstpass.dll`, `Assembly-CSharp.dll`, `UnityEngine.UI.dll` e `UnityEngine.Networking.dll` no domínio Mono.

A documentação pública de referência da Unity contém propriedades antigas do Xbox 360 marcadas com `[Obsolete("Xbox 360 has been removed in >=5.5")]` em `PlayerSettings.bindings.cs`:

https://github.com/Unity-Technologies/UnityCsReference/blob/master/Editor/Mono/PlayerSettings.bindings.cs

Conclusão: não existe um caminho normal de "abrir o projeto e exportar para Xbox 360" com a mesma geração Unity 5.5.0f3. O alvo foi removido da linha 5.5.

## Consequência para o port fiel

O executável Windows original não pode ser executado diretamente no Xbox 360: é um binário Windows x86 com dependências de player Windows. Copiar o EXE e a pasta `_Data` para o console não converte o executável para PowerPC nem fornece o player nativo.

O Mono/Xenon é uma descoberta importante: ele fornece um runtime C# para títulos XEX. Porém, ele não implementa o Unity Player. As DLLs `UnityEngine.*` do jogo são wrappers gerenciados que esperam funções nativas do motor Unity. Sem essas funções, o código do jogo não tem GameObjects, cenas, física, renderização, áudio ou input funcionais.

## Caminhos tecnicamente possíveis

### A. Player Unity Xbox 360 de uma versão anterior

Investigar se há um player Xbox 360 de Unity anterior a 5.5 que possa ser licenciado e usado. Ainda seria necessário provar compatibilidade com assemblies e dados serializados criados em Unity 5.5.0f3. Não presumir compatibilidade retroativa.

### B. Camada de compatibilidade própria sobre Mono/Xenon

Preservar `Assembly-CSharp.dll` e os assets originais, implementar as APIs Unity utilizadas pelo jogo e conectá-las a renderização, física, áudio e input nativos no Xbox 360. Isso mantém o conteúdo e a lógica originais quando possível, mas exige reimplementar uma parcela significativa do motor Unity. O tamanho do trabalho depende da auditoria real de chamadas e objetos, ainda não concluída.

## Decisão de engenharia

Não iniciar um port falso que apenas mostra uma tela, nem substituir a campanha por uma recriação. Primeiro validar Mono/Xenon com um XEX de teste; depois testar a abertura das assemblies originais; em seguida medir a superfície Unity ausente. Só então escolher entre um player antigo compatível ou uma camada própria.

**Estado atual:** os arquivos originais e as assemblies foram inventariados; o runtime Mono/Xenon foi confirmado no código-fonte. Ainda não existe um XEX do Tattletail, nem um teste de carregamento das assemblies originais no console.
