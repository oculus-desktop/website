public class Feedback.Application : Gtk.Application {
    private Gtk.ApplicationWindow window;

    public Application () {
        Object (application_id: "io.github.yourname.feedback", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();
    }

    protected override void activate () {
        // A toast confirms something and offers one way back
        var toast = new Granite.Toast ("Note deleted");
        toast.set_default_action ("Undo");
        toast.default_action.connect (() => message ("Restored"));

        var delete_button = new Gtk.Button.with_label ("Delete Note");
        delete_button.clicked.connect (() => toast.send_notification ());

        // A notification reaches people who are somewhere else
        var notify_button = new Gtk.Button.with_label ("Finish Export");
        notify_button.clicked.connect (() => {
            var notification = new Notification ("Export finished");
            notification.set_body ("Your notes are ready.");
            send_notification ("export", notification);
        });

        // A dialog asks before something that can't be undone
        var erase_button = new Gtk.Button.with_label ("Erase All…");
        erase_button.clicked.connect (confirm_erase);

        var buttons = new Granite.Box (Gtk.Orientation.VERTICAL) {
            halign = Gtk.Align.CENTER,
            valign = Gtk.Align.CENTER
        };
        buttons.append (delete_button);
        buttons.append (notify_button);
        buttons.append (erase_button);

        var overlay = new Gtk.Overlay () { child = buttons };
        overlay.add_overlay (toast);

        window = new Gtk.ApplicationWindow (this) {
            title = "Notes",
            titlebar = new Gtk.HeaderBar (),
            child = overlay,
            default_width = 500,
            default_height = 350
        };
        window.present ();
    }

    private void confirm_erase () {
        var dialog = new Granite.MessageDialog.with_image_from_icon_name (
            "Erase all notes?",
            "Every note is removed from this computer. You can't undo this.",
            "edit-delete",
            Gtk.ButtonsType.CANCEL
        ) {
            modal = true,
            transient_for = window
        };

        var erase = dialog.add_button ("Erase", Gtk.ResponseType.ACCEPT);
        erase.add_css_class (Granite.CssClass.DESTRUCTIVE);

        dialog.response.connect ((response) => {
            if (response == Gtk.ResponseType.ACCEPT) {
                message ("Erased");
            }
            dialog.destroy ();
        });
        dialog.present ();
    }

    public static int main (string[] args) {
        return new Feedback.Application ().run (args);
    }
}
