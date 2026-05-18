from taipy.gui import Gui
import os

page = "# My Taipy App"

Gui(page).run(
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 5000))
)