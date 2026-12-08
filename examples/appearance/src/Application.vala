public class Appearance.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.appearance", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        // Follows the system's light or dark style and accent color from here on
        Granite.init ();
    }

    protected override void activate () {
        var note = new Gtk.Label ("The line beside this note uses the accent color.");
        note.add_css_class ("note");

        // Only if your app offers its own choice: Light, Dark and System
        var style = new Gtk.DropDown.from_strings ({ "System", "Light", "Dark" });
        style.notify["selected"].connect (() => {
            var manager = Granite.StyleManager.get_default ();
            switch (style.selected) {
                case 1:
                    manager.color_scheme = Gtk.InterfaceColorScheme.LIGHT;
                    break;
                case 2:
                    manager.color_scheme = Gtk.InterfaceColorScheme.DARK;
                    break;
                default:
                    manager.color_scheme = Gtk.InterfaceColorScheme.DEFAULT;
                    break;
            }
        });

        var box = new Granite.Box (Gtk.Orientation.VERTICAL) {
            halign = Gtk.Align.CENTER,
            valign = Gtk.Align.CENTER
        };
        box.append (note);
        box.append (style);

        var window = new Gtk.ApplicationWindow (this) {
            title = "Appearance",
            titlebar = new Gtk.HeaderBar (),
            child = box,
            default_width = 500,
            default_height = 300
        };
        window.present ();
    }

    public static int main (string[] args) {
        return new Appearance.Application ().run (args);
    }
}
