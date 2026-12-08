resources = import('gnome').compile_resources(
    'appearance-resources',
    'data/appearance.gresource.xml',
    source_dir: 'data'
)

executable(
    'io.github.yourname.appearance',
    'src/Application.vala', resources,
    dependencies: [dependency('gtk4'), dependency('granite-9')],
    install: true
)
