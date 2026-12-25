#include <stdio.h>
#include <mono/jit/jit.h>
#include <mono/metadata/assembly.h>
#include <xsdk/log.h>

static int open_and_report(const char *label, const char *path)
{
    MonoImageOpenStatus status = MONO_IMAGE_OK;
    MonoAssembly *assembly = mono_assembly_open(path, &status);
    if (assembly) {
        MonoImage *image = mono_assembly_get_image(assembly);
        xsdk_log_write("PASS: %s loaded (%s)", label, mono_image_get_name(image));
        return 0;
    }
    xsdk_log_write("FAIL: %s could not load; MonoImageOpenStatus=%d; path=%s",
                   label, (int)status, path);
    return 1;
}

int main(void)
{
    const char *managed_dir = "game:\\managed";
    const char *game_managed_dir = "game:\\Tattletail\\Managed";
    const char *assembly_path = "game:\\Tattletail\\Managed\\Assembly-CSharp.dll";
    const char *firstpass_path = "game:\\Tattletail\\Managed\\Assembly-CSharp-firstpass.dll";
    const char *unity_path = "game:\\Tattletail\\Managed\\UnityEngine.dll";
    const char *ui_path = "game:\\Tattletail\\Managed\\UnityEngine.UI.dll";
    const char *networking_path = "game:\\Tattletail\\Managed\\UnityEngine.Networking.dll";
    char search_path[256];
    MonoDomain *domain;
    int failures = 0;

    xsdk_log_write("TATTLETAIL MONO PROBE - assembly load only; gameplay is not started");
    mono_set_dirs(managed_dir, managed_dir);
    (void)snprintf(search_path, sizeof(search_path), "%s;%s", managed_dir, game_managed_dir);
    mono_set_assemblies_path(search_path);

    domain = mono_jit_init_version("TattletailProbe", "v4.0.30319");
    if (!domain) {
        xsdk_log_write("FAIL: Mono domain initialization");
        return 1;
    }
    xsdk_log_write("PASS: Mono domain initialized");

    failures += open_and_report("UnityEngine", unity_path);
    failures += open_and_report("UnityEngine.UI", ui_path);
    failures += open_and_report("UnityEngine.Networking", networking_path);
    failures += open_and_report("Assembly-CSharp-firstpass", firstpass_path);
    failures += open_and_report("Assembly-CSharp", assembly_path);

    xsdk_log_write("Probe finished: %d load failures", failures);
    mono_jit_cleanup(domain);
    return failures ? 1 : 0;
}
