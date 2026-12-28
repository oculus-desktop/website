public class Hello.Indicator : Wingpanel.Indicator {
    private Gtk.Image? icon = null;
    private Gtk.Box? popover = null;

    public Indicator () {
        Object (code_name: "io.github.yourname.indicator", visible: true);
    }

    public override Gtk.Widget get_display_widget () {
        if (icon == null) {
            icon = new Gtk.Image.from_icon_name ("starred-symbolic");
        }

        return icon;
    }

    public override Gtk.Widget? get_widget () {
        if (popover == null) {
            var button = new Gtk.Button.with_label ("Start at sign-in") {
                has_frame = false
            };
            button.clicked.connect (() => start_at_sign_in.begin ());

            popover = new Gtk.Box (VERTICAL, 6);
            popover.append (button);
        }

        return popover;
    }

    public override void opened () {}

    public override void closed () {}

    private async void start_at_sign_in () {
        var command = new GenericArray<weak string> ();
        command.add ("io.github.yourname.indicator");

        try {
            yield new Xdp.Portal ().request_background (
                null, "Keep the indicator in the panel", command, AUTOSTART, null
            );
        } catch (Error e) {
            warning ("Cannot start at sign-in: %s", e.message);
        }
    }
}

/* The function the panel looks for in a module */
public Wingpanel.Indicator? get_indicator (Module module, Wingpanel.ServerType server_type) {
    return new Hello.Indicator ();
}
