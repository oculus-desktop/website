public class Translated.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.translate", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();

        // Use the person's language
        Intl.setlocale (LocaleCategory.ALL, "");
        Intl.bindtextdomain (GETTEXT_PACKAGE, LOCALEDIR);
        Intl.bind_textdomain_codeset (GETTEXT_PACKAGE, "UTF-8");
        Intl.textdomain (GETTEXT_PACKAGE);
    }

    protected override void activate () {
        int count = 3;
        var placeholder = new Granite.Placeholder (_("Welcome")) {
            // TRANSLATORS: %d is the number of unread messages
            description = ngettext ("%d unread message", "%d unread messages", count).printf (count)
        };

        var window = new Gtk.ApplicationWindow (this) {
            title = _("Messages"),
            titlebar = new Gtk.HeaderBar (),
            child = placeholder,
            default_width = 500,
            default_height = 300
        };
        window.present ();
    }

    public static int main (string[] args) {
        return new Translated.Application ().run (args);
    }
}
