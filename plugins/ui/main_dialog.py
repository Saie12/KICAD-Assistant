import wx
import wx.lib.sized_controls as sc

class MainDialog(sc.SizedDialog):
    """
    The main user interface dialog for the AI PCB Assistant.
    """
    def __init__(self, parent=None):
        super(MainDialog, self).__init__(parent, title='AI PCB Design Assistant', size=(800, 600),
                                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER)

        self.SetMinSize((400, 300))
        self.Centre()

        pane = self.GetContentsPane()
        pane.SetSizerType("vertical")

        # Menu Bar
        self.menu_bar = wx.MenuBar()
        file_menu = wx.Menu()
        settings_item = file_menu.Append(wx.ID_ANY, "Settings", "Configure plugin settings")
        exit_item = file_menu.Append(wx.ID_EXIT, "Exit", "Exit the assistant")
        self.menu_bar.Append(file_menu, "&File")
        self.SetMenuBar(self.menu_bar)

        # Prompt Input
        prompt_label = wx.StaticText(pane, label="Describe your PCB project:")
        self.prompt_input = wx.TextCtrl(pane, style=wx.TE_MULTILINE | wx.TE_PROCESS_ENTER)
        self.prompt_input.SetValue("e.g., A simple 5V power supply using a 7805 voltage regulator with LED indicator.")
        self.prompt_input.SetSizerProps(expand=True, proportion=1)

        # Generate Button
        self.generate_button = wx.Button(pane, label="Generate PCB Design")
        self.generate_button.SetSizerProps(expand=False, align="center")

        # Progress Bar
        self.progress_bar = wx.Gauge(pane, range=100, style=wx.GA_HORIZONTAL)
        self.progress_bar.SetSizerProps(expand=True)
        self.progress_bar.Hide()

        # Status Text
        status_label = wx.StaticText(pane, label="Status:")
        self.status_text = wx.TextCtrl(pane, style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_RICH2)
        self.status_text.SetSizerProps(expand=True, proportion=1)
        self.status_text.SetMinSize((-1, 100))

        # Bind Events
        self.Bind(wx.EVT_MENU, self.on_settings, settings_item)
        self.Bind(wx.EVT_MENU, self.on_exit, exit_item)
        self.Bind(wx.EVT_BUTTON, self.on_generate, self.generate_button)

        self.Fit()

    def on_generate(self, event):
        """
        Event handler for the 'Generate PCB Design' button.
        This will trigger the AI assistant logic.
        """
        prompt = self.prompt_input.GetValue()
        if not prompt:
            wx.MessageBox("Please enter a description of your PCB project.", "Error", wx.OK | wx.ICON_ERROR)
            return

        # Show progress bar and disable button
        self.progress_bar.Show()
        self.generate_button.Disable()
        self.GetSizer().Layout()

        self.status_text.SetValue("Starting PCB generation...\n")
        self.progress_bar.SetValue(10)

        # ** AI Integration Point **
        # This is where you would call the AI assistant logic
        # For now, we'll simulate a long-running process
        wx.CallLater(1000, self.simulate_progress, 20, "Analyzing requirements...")
        wx.CallLater(2000, self.simulate_progress, 40, "Selecting components...")
        wx.CallLater(3000, self.simulate_progress, 60, "Generating schematic...")
        wx.CallLater(4000, self.simulate_progress, 80, "Placing components and routing...")
        wx.CallLater(5000, self.on_generation_complete)

    def simulate_progress(self, progress, message):
        """
        Simulates the progress of the AI assistant.
        """
        self.progress_bar.SetValue(progress)
        self.status_text.AppendText(f"{message}\n")

    def on_generation_complete(self):
        """
        Called when the PCB generation is complete.
        """
        self.progress_bar.SetValue(100)
        self.status_text.AppendText("PCB design generated successfully!\n")
        self.progress_bar.Hide()
        self.generate_button.Enable()
        self.GetSizer().Layout()
        wx.MessageBox("PCB design generation is complete!", "Success", wx.OK | wx.ICON_INFORMATION)

    def on_settings(self, event):
        """
        Event handler for the 'Settings' menu item.
        """
        wx.MessageBox("Settings dialog not yet implemented.", "Information", wx.OK | wx.ICON_INFORMATION)

    def on_exit(self, event):
        """
        Event handler for the 'Exit' menu item.
        """
        self.Close()