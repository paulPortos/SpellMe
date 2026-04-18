class BaseScreen:
    """Base API for all screens managed by ScreenManager."""

    def __init__(self, manager) -> None:
        """Store a manager reference so screens can navigate."""
        self.manager = manager

    def on_enter(self, **_kwargs) -> None:
        """Lifecycle hook called whenever this screen becomes active."""
        return None

    def on_exit(self) -> None:
        """Lifecycle hook called before switching away from this screen."""
        return None

    def handle_event(self, _event) -> None:
        """Handle one Pygame event dispatched by the app loop."""
        return None

    def update(self, _delta_time: float) -> None:
        """Update state using elapsed frame time in seconds."""
        return None

    def draw(self, _surface) -> None:
        """Render screen visuals onto the given surface."""
        return None
