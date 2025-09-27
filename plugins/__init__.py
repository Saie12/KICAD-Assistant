import kicad.plugins
import os
import wx
import logging
from .ui.main_dialog import MainDialog

# Set up logging
log_file = os.path.join(os.path.dirname(__file__), '..', 'ai_pcb_assistant.log')
logging.basicConfig(level=logging.INFO, filename=log_file, filemode='w',
                    format='%(asctime)s - %(levelname)s - %(message)s')

class AIAssistantPlugin(kicad.plugins.Plugin):
    """
    The main plugin class for the AI PCB Assistant.
    This class is responsible for registering the plugin and its actions with KiCad.
    """

    def __init__(self):
        super().__init__()

    def register(self):
        """
        Register the action to launch the AI PCB Assistant.
        """
        icon_path = os.path.join(os.path.dirname(__file__), 'icon.png')
        self.add_action(
            name="AI PCB Design Assistant",
            callback=self.launch_assistant,
            tooltip="Launch the AI-powered PCB design assistant",
            icon=icon_path
        )
        logging.info("AI PCB Assistant plugin registered.")

    def launch_assistant(self, event):
        """
        Callback to launch the main dialog for the assistant.
        """
        wx.CallAfter(self.show_dialog)

    def show_dialog(self):
        """
        Create and show the main dialog.
        """
        try:
            top_level_windows = wx.GetTopLevelWindows()
            main_frame = next((w for w in top_level_windows if 'KiCad' in w.GetTitle()), None)

            dialog = MainDialog(main_frame)
            dialog.ShowModal()
            dialog.Destroy()
        except Exception as e:
            logging.error(f"Error showing dialog: {e}", exc_info=True)
            wx.MessageBox(f"An unexpected error occurred: {e}", "Error", wx.OK | wx.ICON_ERROR)

# Register the plugin
try:
    AIAssistantPlugin().register()
except Exception as e:
    logging.error(f"Error registering plugin: {e}", exc_info=True)
    # Optionally, inform the user that the plugin failed to load
    #wx.MessageBox(f"Failed to load AI PCB Assistant: {e}", "Plugin Error", wx.OK | wx.ICON_ERROR)