## Copyright (C) 2012-2013  Daniel Pavel
## Copyright (C) 2014-2024  Solaar Contributors https://pwr-solaar.github.io/Solaar/
##
## This program is free software; you can redistribute it and/or modify
## it under the terms of the GNU General Public License as published by
## the Free Software Foundation; either version 2 of the License, or
## (at your option) any later version.
##
## This program is distributed in the hope that it will be useful,
## but WITHOUT ANY WARRANTY; without even the implied warranty of
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
## GNU General Public License for more details.
##
## You should have received a copy of the GNU General Public License along
## with this program; if not, write to the Free Software Foundation, Inc.,
## 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.

"""Application stylesheet for the Solaar windows.

Every colour is taken from a GTK theme colour rather than written out, so the
result follows whichever theme the user runs, light or dark, instead of
imposing a palette of its own. The stylesheet only adjusts spacing, shape and
weight, which is what makes the window look dated; it never changes which
widgets exist or what they do.

Loaded at application priority, so a user stylesheet in
`~/.config/gtk-3.0/gtk.css` still wins.
"""

import logging

import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gdk  # NOQA: E402
from gi.repository import Gtk  # NOQA: E402

logger = logging.getLogger(__name__)

STYLE = b"""
/* Window background, so the device list reads as a card sitting on it. */
.solaar {
    background-color: @theme_bg_color;
}

.solaar-content {
    padding: 2px 2px 2px 4px;
}

/* Device list ------------------------------------------------------------ */

.solaar-sidebar {
    background-color: @theme_base_color;
    border: 1px solid alpha(@borders, 0.7);
    border-radius: 12px;
    padding: 4px;
}

/* A tree view paints selection per column, so a corner radius here is drawn
   once per cell and the row breaks into separate pills. Keep the row square
   and let the surrounding card carry the shape. */
.solaar-sidebar treeview.view {
    background-color: transparent;
    min-height: 32px;
}

.solaar-sidebar treeview.view:hover {
    background-color: alpha(@theme_fg_color, 0.06);
}

.solaar-sidebar treeview.view:selected {
    background-color: @theme_selected_bg_color;
    color: @theme_selected_fg_color;
}

/* Device panel ----------------------------------------------------------- */

.solaar-device-title {
    font-size: 15pt;
    font-weight: 700;
    padding: 4px 2px 2px 2px;
}

.solaar-empty {
    color: alpha(@theme_fg_color, 0.55);
    font-size: 11pt;
}

/* Battery and link status --------------------------------------------------
   Indented to the same place as the settings rows below, so the panel has one
   left edge instead of two. The label names the value; the value is the point,
   so the label steps back. */
.solaar-status {
    padding: 2px 12px;
}

.solaar-status-label {
    color: alpha(@theme_fg_color, 0.65);
}

/* A hairline reads as a division; a heavy rule reads as a border. */
.solaar separator {
    background-color: alpha(@borders, 0.45);
    min-height: 1px;
    min-width: 1px;
    margin: 4px 0;
}

/* Settings --------------------------------------------------------------- */

/* The settings are a long list of label-on-the-left, control-on-the-right
   rows. Across a wide window the eye loses the line between the two, so the
   rows are given a surface of their own and a hairline between them: the
   boxed list every desktop has converged on. */
.solaar-settings {
    background-color: @theme_base_color;
    border: 1px solid alpha(@borders, 0.7);
    border-radius: 12px;
}

/* Section headings sit in the same column as the rows, so they have to carry
   their own weight: smaller and quieter than a title, but unmistakably not a
   setting. */
.solaar-section {
    font-size: 9pt;
    font-weight: 700;
    color: alpha(@theme_fg_color, 0.6);
    padding: 14px 12px 6px 12px;
}

.solaar-settings > box {
    min-height: 40px;
    padding: 4px 12px;
    border-bottom: 1px solid alpha(@borders, 0.4);
}

.solaar-settings > box:last-child {
    border-bottom: none;
}

.solaar-settings > box:hover {
    background-color: alpha(@theme_fg_color, 0.04);
}

/* The per-setting lock ---------------------------------------------------- */

/* Flat by design, so it needs a hover surface to read as something you can
   press rather than as a status icon printed on the row. */
.solaar button.solaar-lock {
    padding: 2px 6px;
    border-radius: 8px;
    min-height: 0;
}

.solaar button.solaar-lock:hover {
    background-color: alpha(@theme_fg_color, 0.10);
}

/* Editable, held, and not managed at all: three steps back from full strength,
   so the state is visible without hovering for the tooltip. */
image.solaar-lock-locked {
    color: alpha(@theme_fg_color, 0.7);
}

image.solaar-lock-ignored {
    color: alpha(@theme_fg_color, 0.4);
}

/* Controls --------------------------------------------------------------- */

.solaar button {
    border-radius: 8px;
    padding: 5px 12px;
}

.solaar entry,
.solaar combobox button,
.solaar spinbutton {
    border-radius: 8px;
}

.solaar-actionbar {
    padding-top: 6px;
}

.solaar-actionbar button {
    padding: 6px 14px;
}

/* Assistant pages inherit none of the above, so shape them directly. */
assistant .solaar-device-title {
    font-size: 13pt;
}
"""


def apply_style() -> bool:
    """Load the Solaar stylesheet for every window on the default screen.

    Returns False when there is no screen to style, which is the case for
    command line runs and for tests.
    """
    screen = Gdk.Screen.get_default()
    if screen is None:
        return False

    provider = Gtk.CssProvider()
    try:
        provider.load_from_data(STYLE)
    except Exception:
        # A stylesheet is never worth failing to start over.
        logger.warning("could not load the Solaar stylesheet", exc_info=True)
        return False

    Gtk.StyleContext.add_provider_for_screen(screen, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    return True
