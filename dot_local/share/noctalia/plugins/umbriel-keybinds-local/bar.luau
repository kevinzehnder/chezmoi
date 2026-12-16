--!nonstrict
-- Bar widget: a keyboard glyph that opens the read-only keybind panel.

local function render()
  barWidget.setGlyph("keyboard")
  barWidget.setTooltip(noctalia.tr("widget.tooltip"))
end

function onClick()
  noctalia.togglePanel("local/umbriel-keybinds:panel")
end

render()
