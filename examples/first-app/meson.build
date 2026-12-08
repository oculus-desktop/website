project('io.github.yourname.hello', 'vala', 'c')

executable(
    meson.project_name(),
    'src/Application.vala',
    dependencies: [dependency('gtk4'), dependency('granite-9')],
    install: true
)
install_data(
    'data/hello.desktop',
    install_dir: get_option('datadir') / 'applications',
    rename: meson.project_name() + '.desktop'
)
install_data(
    'data/hello.metainfo.xml',
    install_dir: get_option('datadir') / 'metainfo',
    rename: meson.project_name() + '.metainfo.xml'
)
install_data(
    'data/icon.svg',
    install_dir: get_option('datadir') / 'icons' / 'hicolor' / 'scalable' / 'apps',
    rename: meson.project_name() + '.svg'
)
