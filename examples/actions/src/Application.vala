public class Actions.Application : Gtk.Application {
    public Application () {
        Object (application_id: "io.github.yourname.actions", flags: ApplicationFlags.DEFAULT_FLAGS);
    }

    protected override void startup () {
        base.startup ();
        Granite.init ();

        var new_action = new SimpleAction ("new", null);
        new_action.activate.connect (() => message ("New document"));
        add_action (new_action);

        var quit_action = new SimpleAction ("quit", null);
        quit_action.activate.connect (quit);
        add_action (quit_action);

        set_accels_for_action ("app.new", { "<Control>n" });
        set_accels_for_action ("app.quit", { "<Control>q" });
    }

    protected override void activate () {
        // An icon button for the action, with its shortcut in the tooltip
        var new_button = new Gtk.Button.from_icon_name ("document-new") {
            action_name = "app.new",
            tooltip_markup = Granite.markup_accel_tooltip (get_accels_for_action ("app.new"), "New document")
        };
        new_button.add_css_class (Granite.STYLE_CLASS_LARGE_ICONS);

        // A menu for the same actions
        var menu = new Menu ();
        menu.append ("New Document", "app.new");
        menu.append ("Quit", "app.quit");

        var menu_button = new Gtk.MenuButton () {
            icon_name = "open-menu",
            menu_model = menu,
            primary = true,
            tooltip_text = "Main Menu"
        };
        menu_button.add_css_class (Granite.STYLE_CLASS_LARGE_ICONS);

        var header = new Gtk.HeaderBar ();
        header.pack_start (new_button);
        header.pack_end (menu_button);

        var window = new Gtk.ApplicationWindow (this) {
            title = "Actions",
            titlebar = header,
            default_width = 500,
            default_height = 300
        };
        window.present ();
    }

    public static int main (string[] args) {
        return new Actions.Application ().run (args);
    }
}
