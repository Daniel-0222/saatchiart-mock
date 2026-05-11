### 描述

The color swatch filter on category pages is non-functional. Clicking on any color swatch does nothing.

### 复现步骤

1. Navigate to any category page (e.g. `/paintings`)
2. Scroll down in the left sidebar to the "Color" filter section
3. Click on any color swatch (e.g. the red circle)
4. Observe whether the artworks filter

### 期望行为

Clicking a color swatch should filter the artwork grid to show works that predominantly feature the selected color. The selected swatch should show an active state (e.g. border highlight). On the original Saatchi Art site, color filtering is a prominent feature.

### 实际行为

Clicking a color swatch has no effect. The swatches have no click handler and no backend endpoint supports color-based filtering. They appear purely decorative.
