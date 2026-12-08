executable(
    'io.github.yourname.settings',
    'src/Application.vala',
    dependencies: [dependency('gtk4'), dependency('granite-9')],
    install: true
)
install_data(
    'data/settings.gschema.xml',
    install_dir: get_option('datadir') / 'glib-2.0' / 'schemas',
    rename: 'io.github.yourname.settings.gschema.xml'
)
# Compile the schemas so that the installed app can read them
import('gnome').post_install(glib_compile_schemas: true)
