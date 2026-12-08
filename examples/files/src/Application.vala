public class Editor.Application : Gtk.Application {
    private Gtk.TextView text_view;
    private Gtk.ApplicationWindow window;

    public Application () {
        Object (application_id: "io.github.yourname.files", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();
    }

    protected override void activate () {
        text_view = new Gtk.TextView () {
            left_margin = 12,
            right_margin = 12,
            top_margin = 12
        };

        var open_button = new Gtk.Button.with_label ("Open…");
        open_button.clicked.connect (() => open_file.begin ());
        var save_button = new Gtk.Button.with_label ("Save As…");
        save_button.clicked.connect (() => save_file.begin ());

        var header = new Gtk.HeaderBar ();
        header.pack_start (open_button);
        header.pack_end (save_button);

        window = new Gtk.ApplicationWindow (this) {
            title = "Untitled",
            titlebar = header,
            child = new Gtk.ScrolledWindow () { child = text_view },
            default_width = 600,
            default_height = 400
        };

        // Accept a file dropped on the window
        var drop = new Gtk.DropTarget (typeof (File), Gdk.DragAction.COPY);
        drop.drop.connect ((value) => {
            load.begin ((File) value.get_object ());
            return true;
        });
        window.child.add_controller (drop);

        window.present ();
    }

    // The file chooser runs outside the sandbox, so this needs no file system permission.
    // It also offers network and cloud drives.
    private async void open_file () {
        try {
            var file = yield new Gtk.FileDialog ().open (window, null);
            yield load (file);
        } catch (Error e) {
            // Also reached when the person cancels
            debug (e.message);
        }
    }

    private async void load (File file) {
        try {
            uint8[] contents;
            yield file.load_contents_async (null, out contents, null);
            text_view.buffer.text = ((string) contents).make_valid ();
            window.title = file.get_basename ();
        } catch (Error e) {
            warning (e.message);
        }
    }

    private async void save_file () {
        try {
            var file = yield new Gtk.FileDialog () { initial_name = "Untitled.txt" }.save (window, null);
            var bytes = new Bytes (text_view.buffer.text.data);
            yield file.replace_contents_bytes_async (bytes, null, false, FileCreateFlags.NONE, null, null);
            window.title = file.get_basename ();
        } catch (Error e) {
            debug (e.message);
        }
    }

    public static int main (string[] args) {
        return new Editor.Application ().run (args);
    }
}
