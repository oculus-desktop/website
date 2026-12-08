#!/bin/sh
# Fictional documents for the Files screenshots. Run in the VM as the screenshot user.
cd "$HOME/Documents" || exit 1
mkdir -p Recipes Trip Work
printf 'item,amount\nRent,1200\nGroceries,420\nTravel,150\n' > 'Budget 2027.csv'
printf 'Call the plumber\nReturn library books\n' > Notes.txt
printf '# Itinerary\n\nFriday: drive to the coast.\n' > Trip/Itinerary.md
printf 'Boots\nRain jacket\nCharger\n' > 'Trip/Packing list.txt'
printf 'Leek and potato soup\n' > 'Recipes/Soup.txt'
printf 'Quarterly plan, draft\n' > 'Work/Plan.txt'
