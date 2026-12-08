public class Hello.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.hello", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();
    }

    protected override void activate () {
        if (active_window != null) {
            active_window.present ();
            return;
        }

        var welcome = new Granite.Placeholder ("Hello, Oculus") {
            description = "This is your first app.",
            icon = new ThemedIcon ("application-default-icon")
        };

        var window = new Gtk.ApplicationWindow (this) {
            title = "Hello",
            titlebar = new Gtk.HeaderBar (),
            child = welcome,
            default_width = 600,
            default_height = 400
        };
        window.present ();
    }

    public static int main (string[] args) {
        return new Hello.Application ().run (args);
    }
}
