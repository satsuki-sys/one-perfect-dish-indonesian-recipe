#!/usr/bin/env python3
"""Write one concrete Indonesian recipe (soto ayam) to /output/entry.txt."""
import os

RECIPE = """SOTO AYAM - Java's golden turmeric chicken soup. Serves 4.

Simmer 500 g bone-in chicken thighs in 1.2 L water with 3 bruised lemongrass stalks, 3 cm galangal, 3 kaffir lime leaves, 2 daun salam and 1 tsp salt, 25 minutes over medium heat, until the meat shreds easily. Lift out; shred.

Blend 6 shallots, 4 garlic cloves, 3 cm turmeric, 2 cm ginger, 3 candlenuts, 1 tsp coriander and 1/2 tsp white pepper. Fry the paste in 2 tbsp oil, medium heat, 4 minutes, until dark gold and fragrant; stir into the broth and simmer 10 minutes. Season bright and lightly salty; a pinch of sugar if needed.

Soak 100 g rice vermicelli until soft. Divide it with 100 g bean sprouts between bowls; ladle over the broth and top with the chicken, 2 eggs, boiled 10 min, fried shallots and celery leaves. Squeeze lime over, add sambal and kecap manis.

Clear gold broth, smelling of lemongrass and fried shallots; soft chicken threads, silky noodles, crisp sprouts, and lime that wakes the bowl up. Serve hot.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
