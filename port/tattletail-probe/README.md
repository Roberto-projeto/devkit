# Tattletail Mono assembly probe

This is a diagnostic XEX, not the game. It tests whether the Mono/Xenon runtime can initialize and open the original managed DLL files without invoking game code.

## Build prerequisites

1. Build `xenosworks/mono-xenon` on Linux/WSL using its `xsdk/build.sh` instructions. This produces the Mono static library, headers and .NET 4.5 class libraries in `build-xsdk/`.
2. Build the xsdk toolchain and libraries required by this repository.
3. Configure this folder with the xsdk CMake toolchain and `MONO_XENON_BUILD` pointing to Mono's output folder:

```sh
cmake -S port/tattletail-probe -B build/tattletail-probe \
  -DCMAKE_TOOLCHAIN_FILE=/path/to/xsdk/cmake/xsdk.cmake \
  -DMONO_XENON_BUILD=/path/to/mono-xenon/build-xsdk
cmake --build build/tattletail-probe -j2
```

## Files on the console

The title expects this layout on the game drive:

```text
game:\\default.xex
game:\\managed\\              # Mono/Xenon .NET 4.5 managed class libraries
game:\\Tattletail\\Managed\\
  Assembly-CSharp.dll
  Assembly-CSharp-firstpass.dll
  UnityEngine.dll
```

Use the original three DLLs from the supplied `_Data/Managed` directory. Do not replace the Mono runtime's `mscorlib.dll` or class libraries with the Windows Unity copies for this first probe.

## Expected log

The XEX logs whether Mono initialized and whether each original DLL (`UnityEngine.dll`, `UnityEngine.UI.dll`, `UnityEngine.Networking.dll`, `Assembly-CSharp-firstpass.dll` and `Assembly-CSharp.dll`) could be opened. A successful open only proves metadata loading; it does not prove Unity native calls resolve or that gameplay can run. No scene is loaded and no game code is executed.

This probe has not yet been built or run on the physical console. The first build/run must be recorded separately.
