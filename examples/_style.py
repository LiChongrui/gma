"""Shared look for the example gallery.

Every example in ``examples/`` draws one figure with the same title block, the
same panel background and the same caption rhythm, so the gallery reads as one
set instead of a pile of unrelated images.

The helpers below only handle layout; the data work stays in each example.

Run: imported by examples/*.py
"""

import gma                    # noqa: F401  gma must load before matplotlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

PANEL_BG = '#E8F1F8'        # map background, pale water blue
LAND_FILL = '#E6DCC3'       # polygon fill, warm sand
LAND_EDGE = '#8A7B5A'       # polygon outline
TEXT_DARK = '#2F3742'       # panel names
TEXT_MID = '#5F6B7A'        # notes, subtitle
TEXT_ACCENT = '#1F4E79'     # the one number worth reading
TEXT_BODY = '#3C4450'       # summary paragraphs

FIG_W, FIG_H = 13.4, 5.4
MARGIN_LEFT = 0.03

TITLE_SIZE, SUBTITLE_SIZE = 19, 10.5
NAME_SIZE, VALUE_SIZE, NOTE_SIZE = 11.5, 14.5, 9


def figure(width=FIG_W, height=FIG_H):
    """A blank figure on a white page, the size the gallery expects."""
    return plt.figure(figsize=(width, height), facecolor='white')


def headline(fig, title, subtitle, left=MARGIN_LEFT, top=0.972):
    """The bold title and the one-line subtitle above the panels."""
    fig.text(left, top, title, fontsize=TITLE_SIZE, fontweight='bold',
             color='black', ha='left', va='top')
    fig.text(left, top - 0.060, subtitle, fontsize=SUBTITLE_SIZE, color=TEXT_MID,
             ha='left', va='top')


def panel(fig, slot):
    """Add one map panel at ``slot`` = [left, bottom, width, height]."""
    ax = fig.add_axes(slot, facecolor=PANEL_BG)
    ax.patch.set_alpha(1.0)
    return ax


def fill_panel(ax, ratio):
    """Widen the data window to the panel ratio, so the frame is fully used.

    ``ratio`` is width / height of the panel in inches. Call it after the frame
    has drawn, so the limits are the ones its own data needs.
    """
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    width = max(x1 - x0, (y1 - y0) * ratio)
    middle_x, middle_y = (x0 + x1) / 2, (y0 + y1) / 2
    ax.set_aspect('auto')
    ax.set_xlim(middle_x - width / 2, middle_x + width / 2)
    ax.set_ylim(middle_y - width / ratio / 2,
                middle_y + width / ratio / 2)


def slot_ratio(fig, slot):
    """Width / height of a slot, in inches, for a figure of this size."""
    fig_w, fig_h = fig.get_size_inches()
    return slot[2] * fig_w / (slot[3] * fig_h)


def row(fig, count, left=MARGIN_LEFT, width=0.29, gap=0.04, bottom=0.28,
        height=0.55):
    """``count`` equal slots in one row, plus the ratio they should keep."""
    slots = [[left + i * (width + gap), bottom, width, height] for i in range(count)]
    return slots, slot_ratio(fig, slots[0])


def caption(fig, left, top, name, value, note='', extra=''):
    """The caption under a panel: name, the number, then two grey lines."""
    fig.text(left, top, name, fontsize=NAME_SIZE, color=TEXT_DARK,
             ha='left', va='top')
    fig.text(left, top - 0.037, value, fontsize=VALUE_SIZE, color=TEXT_ACCENT,
             ha='left', va='top')
    if note:
        fig.text(left, top - 0.077, note, fontsize=NOTE_SIZE, color=TEXT_MID,
                 ha='left', va='top')
    if extra:
        fig.text(left, top - 0.107, extra, fontsize=NOTE_SIZE, color=TEXT_MID,
                 ha='left', va='top')


def save(fig, path, dpi=150):
    """Write the figure with tight margins, then close it."""
    fig.savefig(path, dpi=dpi, bbox_inches='tight', pad_inches=0.08)
    plt.close(fig)
    print('saved', path)
