app_id = 'io.github.yourname.dock'

executable(
    app_id,
    'src/Application.vala',
    dependencies: [dependency('gtk4'), dependency('granite-9')],
    install: true
)
install_data(
    'data/dock.desktop',
    install_dir: get_option('datadir') / 'applications',
    rename: app_id + '.desktop'
)
install_data(
    'data/dock.service',
    install_dir: get_option('datadir') / 'dbus-1' / 'services',
    rename: app_id + '.service'
)
