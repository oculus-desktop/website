public class Layouts.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.layouts", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();
    }

    protected override void activate () {
        // A sidebar: a list with its own header bar and an action bar below
        var list = new Gtk.ListBox ();
        list.append (new Granite.ListItem () { text = "Inbox", description = "3 unread" });
        list.append (new Granite.ListItem () { text = "Archive" });

        var action_bar = new Gtk.ActionBar ();
        action_bar.pack_start (new Gtk.Button.from_icon_name ("list-add-symbolic") {
            tooltip_text = "Add folder"
        });

        var sidebar = new Granite.ToolBox () {
            content = new Gtk.ScrolledWindow () { child = list }
        };
        // Each side has its own header bar, with the window buttons for that side
        var sidebar_header = new Gtk.HeaderBar () {
            show_title_buttons = false,
            title_widget = new Gtk.Label ("")
        };
        sidebar_header.pack_start (new Gtk.WindowControls (Gtk.PackType.START));
        sidebar.add_top_bar (sidebar_header);
        sidebar.add_bottom_bar (action_bar);

        // A form: labels in the first column, fields in the second
        var form = new Gtk.Grid () {
            column_spacing = 12,
            row_spacing = 12
        };
        var name_entry = new Gtk.Entry () { hexpand = true };
        var notify_switch = new Gtk.Switch () { halign = Gtk.Align.START };
        form.attach (new Gtk.Label ("Name") { xalign = 1 }, 0, 0);
        form.attach (name_entry, 1, 0);
        form.attach (new Gtk.Label ("Notifications") { xalign = 1 }, 0, 1);
        form.attach (notify_switch, 1, 1);

        // A column: Granite.Box spaces its children consistently
        var page = new Granite.Box (Gtk.Orientation.VERTICAL, DOUBLE) {
            margin_top = 12,
            margin_bottom = 12,
            margin_start = 12,
            margin_end = 12
        };
        page.append (new Granite.HeaderLabel ("Folder") {
            secondary_text = "Settings for the selected folder.",
            size = H2
        });
        page.append (form);

        var content = new Granite.ToolBox () { content = page };
        var content_header = new Gtk.HeaderBar () { show_title_buttons = false };
        content_header.pack_end (new Gtk.WindowControls (Gtk.PackType.END));
        content.add_top_bar (content_header);

        var paned = new Gtk.Paned (Gtk.Orientation.HORIZONTAL) {
            start_child = sidebar,
            end_child = content,
            resize_start_child = false,
            shrink_start_child = false,
            shrink_end_child = false,
            position = 200
        };

        var window = new Gtk.ApplicationWindow (this) {
            title = "Folders",
            child = paned,
            // An empty title bar, since the header bars are inside the window
            titlebar = new Gtk.Grid () { visible = false },
            default_width = 700,
            default_height = 450
        };
        window.present ();
    }

    public static int main (string[] args) {
        return new Layouts.Application ().run (args);
    }
}
