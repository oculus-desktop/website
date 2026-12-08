public class Downloads.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.dock", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();

        // Runs from the dock menu item of the same name, even when the app wasn't open
        var new_download = new SimpleAction ("new-download", null);
        new_download.activate.connect (() => {
            activate ();
            show_status.begin ();
        });
        add_action (new_download);
    }

    protected override void activate () {
        if (active_window != null) {
            active_window.present ();
            return;
        }

        var button = new Gtk.Button.with_label ("Start Download") {
            halign = Gtk.Align.CENTER,
            valign = Gtk.Align.CENTER,
            action_name = "app.new-download"
        };

        var window = new Gtk.ApplicationWindow (this) {
            title = "Downloads",
            titlebar = new Gtk.HeaderBar (),
            child = button,
            default_width = 400,
            default_height = 250
        };
        window.present ();
    }

    private async void show_status () {
        try {
            yield Granite.Services.Application.set_progress_visible (true);
            yield Granite.Services.Application.set_progress (0.4);
            yield Granite.Services.Application.set_badge (2);
            yield Granite.Services.Application.set_badge_visible (true);
        } catch (Error e) {
            warning (e.message);
        }
    }

    public static int main (string[] args) {
        return new Downloads.Application ().run (args);
    }
}
