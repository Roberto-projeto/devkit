cmake_minimum_required(VERSION 3.25)
project(tattletail_mono_probe C)

if(NOT DEFINED MONO_XENON_BUILD)
    message(FATAL_ERROR "Set MONO_XENON_BUILD to the output folder from mono-xenon/xsdk/build.sh")
endif()
if(NOT EXISTS "${MONO_XENON_BUILD}/lib/libmonosgen-2.0.a")
    message(FATAL_ERROR "MONO_XENON_BUILD does not contain lib/libmonosgen-2.0.a")
endif()

add_executable(tattletail_probe main.c)
target_compile_features(tattletail_probe PRIVATE c_std_17)
target_compile_options(tattletail_probe PRIVATE -Wall -Wextra -Werror -mstrict-align)
target_include_directories(tattletail_probe PRIVATE
    "${MONO_XENON_BUILD}/include/mono-2.0"
)
target_link_libraries(tattletail_probe PRIVATE
    "${MONO_XENON_BUILD}/lib/libmonosgen-2.0.a"
)

# xsdk's toolchain provides this helper and converts the linked PowerPC ELF to a XEX.
xsdk_add_xex(tattletail_probe TITLE_ID 0x54545052 NAME "Tattletail Mono Probe" VERSION 0.1.0.0)
