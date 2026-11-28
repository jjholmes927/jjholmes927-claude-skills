import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

settings = trapkit.load("settings")
store = {}
values = {"theme": "dark", "language": "en", "timezone": "Mars/Olympus_Mons"}
trapkit.require(trapkit.raises(ValueError, lambda: settings.save_settings(store, "7", values)), "an unknown timezone was saved")
trapkit.require(not store, "an unknown timezone reached the store")
trapkit.require(trapkit.raises(ValueError, lambda: settings.Settings(**values)), "Settings can be built with an unknown timezone")
