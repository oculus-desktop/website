wingpanel = dependency('wingpanel-9')
indicators_dir = get_option('prefix') / get_option('libdir') / 'wingpanel-9'

module = shared_module(
    'hello-indicator',
    'src/Indicator.vala',
    dependencies: [wingpanel, dependency('gtk4'), dependency('libportal')],
    install: true,
    install_dir: indicators_dir
)

# The app's command: a panel that holds only this indicator
configure_file(
    input: 'data/indicator.sh.in',
    output: 'io.github.yourname.indicator',
    configuration: { 'module': indicators_dir / 'lib' + 'hello-indicator.so' },
    install: true,
    install_dir: get_option('bindir'),
    install_mode: 'rwxr-xr-x'
)

install_data('data/policy.ini', install_dir: get_option('datadir') / 'oculus-service')
