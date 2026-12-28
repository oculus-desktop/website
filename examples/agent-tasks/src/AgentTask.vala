/* Give the person's AI agent a task on a folder, and wait for the file it was asked to write. */

[DBus (name = "com.oculusdesktop.AgentTasks")]
public interface AgentTasks : Object {
    public struct ResultFile {
        public string name;
        public uint8[] data;
    }

    public signal void changed (string id, string state, string message);

    public abstract async string run (
        string title, string prompt, UnixInputStream folder, HashTable<string, Variant> options
    ) throws Error;
    public abstract async void status (string id, out string state, out string message) throws Error;
    public abstract async void result (string id, out string answer, out ResultFile[] files) throws Error;
    public abstract async void cancel (string id) throws Error;
    public abstract async void remove (string id) throws Error;
}

public async string? summarise (string folder) throws Error {
    AgentTasks tasks = yield Bus.get_proxy (
        BusType.SESSION, "com.oculusdesktop.AgentTasks", "/com/oculusdesktop/AgentTasks"
    );

    var fd = Posix.open (folder, Posix.O_RDONLY);
    if (fd < 0) {
        throw new IOError.FAILED ("Could not open the folder");
    }

    /* Listen before asking, so that no change is missed */
    var states = new HashTable<string, string> (str_hash, str_equal);
    var waiting = false;
    var listening = tasks.changed.connect ((id, state, message) => {
        states[id] = state;
        /* A signal can also arrive while another call is under way: only resume the wait below */
        if (waiting) {
            waiting = false;
            summarise.callback ();
        }
    });

    var options = new HashTable<string, Variant> (str_hash, str_equal);
    options["commands"] = false;
    var id = yield tasks.run (
        "Summarise the folder",
        "Read the files here and write a short summary of them to /out/summary.md.",
        new UnixInputStream (fd, true),
        options
    );

    /* The person is asked first, then the task waits its turn and runs */
    while (!(states[id] in new string[] { "done", "failed", "cancelled", "denied" })) {
        waiting = true;
        yield;
    }
    tasks.disconnect (listening);

    string? summary = null;
    if (states[id] == "done") {
        string answer;
        AgentTasks.ResultFile[] files;
        yield tasks.result (id, out answer, out files);
        foreach (var file in files) {
            if (file.name == "summary.md") {
                summary = ((string) file.data).substring (0, file.data.length).make_valid ();
            }
        }
    }
    yield tasks.remove (id);
    return summary;
}
