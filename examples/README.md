# Guide examples

The code shown on /developers/apps/ comes from these files (`example()` in scripts/build.py). After changing one,
build them against the SDK:

    flatpak run org.flatpak.Builder --force-clean build-dir first-app/io.github.yourname.hello.yml
    flatpak run org.flatpak.Builder --force-clean build-dir io.github.yourname.examples.yml
