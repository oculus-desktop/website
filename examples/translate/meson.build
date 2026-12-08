i18n = import('i18n')
app_id = 'io.github.yourname.translate'

executable(
    app_id,
    'src/Application.vala', 'src/Config.vapi',
    c_args: [
        '-DGETTEXT_PACKAGE="@0@"'.format(app_id),
        '-DLOCALEDIR="@0@"'.format(get_option('prefix') / get_option('localedir'))
    ],
    dependencies: [dependency('gtk4'), dependency('granite-9')],
    install: true
)
subdir('po')
