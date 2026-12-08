public class Preferences.Application : Gtk.Application {
    private Settings settings;

    public Application () {
        Object (application_id: "io.github.yourname.settings", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();
        settings = new Settings ("io.github.yourname.settings");
    }

    protected override void activate () {
        var spell_check = new Gtk.Switch () { valign = Gtk.Align.CENTER };
        var row = new Granite.Box (Gtk.Orientation.HORIZONTAL) {
            halign = Gtk.Align.CENTER,
            valign = Gtk.Align.CENTER
        };
        row.append (new Gtk.Label ("Spell checking"));
        row.append (spell_check);

        // Changes are saved as they happen
        settings.bind ("spell-check", spell_check, "active", SettingsBindFlags.DEFAULT);

        var window = new Gtk.ApplicationWindow (this) {
            title = "Settings",
            titlebar = new Gtk.HeaderBar (),
            child = row
        };

        // Restore the size, then keep it up to date
        settings.bind ("window-width", window, "default-width", SettingsBindFlags.DEFAULT);
        settings.bind ("window-height", window, "default-height", SettingsBindFlags.DEFAULT);
        settings.bind ("window-maximized", window, "maximized", SettingsBindFlags.DEFAULT);

        window.present ();
    }

    public static int main (string[] args) {
        return new Preferences.Application ().run (args);
    }
}
