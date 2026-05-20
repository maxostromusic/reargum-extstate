# Tester.py
from pathlib import Path
import argparse

from SendArgs import launch

RECEIVER_SCRIPT: Path = Path(__file__).parent / 'Tester.lua'

launch(
	f'--nonewinst --noactivate --startscript "{RECEIVER_SCRIPT}" test greg'
)

launch(
	'--noactivate',
	'test',
	'greg',
	nonewinst=True,
	noactivate=False,
	startscript=RECEIVER_SCRIPT
)

launch(
	('--noactivate', 'test', 'greg'),
	nonewinst=True,
	noactivate=False,
	startscript=RECEIVER_SCRIPT
)

launch(
	_tolist=('--noactivate', 'test', 'greg'),
	nonewinst=True,
	noactivate=False,
	startscript=RECEIVER_SCRIPT
)

launch(
	['--noactivate', 'test', 'greg'],
	nonewinst=True,
	noactivate=False,
	startscript=RECEIVER_SCRIPT
)

launch(
	_tolist=['--noactivate', 'test', 'greg'],
	nonewinst=True,
	noactivate=False,
	startscript=RECEIVER_SCRIPT
)

ns = argparse.Namespace()
ns.args = ['test', 'greg']
ns.nonewinst = True
ns.noactivate = True
ns.startscript = RECEIVER_SCRIPT

launch(
	ns,
	nonewinst=False,
	noactivate=True,
	startscript=RECEIVER_SCRIPT
)

launch(
	_namespace=ns,
	nonewinst=False,
	noactivate=True,
	startscript=RECEIVER_SCRIPT
)

#launch(	# don't forget to adjust TOTAL_ARGS in Tester.lua to 1 before this test
#	'greg',
#	nonewinst=True,
#	noactivate=True,
#	startscript=RECEIVER_SCRIPT
#)

#launch(	# 3000 symbols test (watch out)
#	f'--startscript "{RECEIVER_SCRIPT}" test "Once upon a time, in a quiet village nestled between rolling hills and dense forests, there lived a community of people who valued stories above all else. Each morning, the sun would rise over the horizon, spilling golden light across the fields of wheat and the winding rivers that cut through the land. The villagers would awaken to the sound of birds singing, the gentle rustling of leaves, and the distant hum of the blacksmith hammering iron. Life in the village was simple yet vibrant. Children ran freely across the meadows, chasing after butterflies and pretending to be knights or explorers, while elders sat beneath the shade of ancient trees, recounting tales of heroism, adventure, and the mysteries of the world beyond the hills. The market square was always alive with color and movement. Stalls overflowed with fresh fruits, baked bread, handcrafted pottery, and woven fabrics of every hue imaginable. Merchants called out to passersby, their voices blending with the laughter of children and the soft murmur of neighbors exchanging news. Every object in the market told a story. A basket of apples spoke of the orchard where they had grown, cared for by hands that knew the rhythm of the seasons. A finely carved wooden flute told of the artisan who had spent months perfecting its tone, hoping it would bring joy to the one who played it. Even the smallest trinkets held significance, reminders of human creativity, patience, and the desire to leave a mark upon the world. At the heart of the village stood a great library, a towering structure of stone and timber, filled with the accumulated wisdom of generations. Its shelves were lined with scrolls, manuscripts, and books, each page a doorway to distant lands, forgotten civilizations, or profound insights into the human experience. Scholars and curious minds alike would spend hours wandering among the aisles, reading and learning, finding inspiration in the words of those who had come before. Some books contained fantastical tales of magic and heroism, others offered meticulous observations of the natural world. There were records of history, guides to craftsmanship, treatises on philosophy, and collections of poetry that captured the essence of emotion and thought. The library was more than a building; it was a living testament to the power of knowledge, imagination, and the enduring human spirit. Evenings in the village carried a gentle serenity. As the sun dipped below the horizon, painting the sky with shades of pink, orange, and violet, villagers would gather in small groups. Some shared stories around fires, their faces glowing in the flickering light, while others strolled along cobblestone paths lined with lanterns that illuminated the night in a soft golden hue. Music filled the air—soft melodies played on lutes, flutes, and drums, accompanied by the harmonious voices of those who sang. The night sky, vast and sparkling with countless stars, reminded all who gazed upward of the infinite possibilities that lay beyond their familiar surroundings. Dreams were nurtured in those moments, whether of distant travels, artistic pursuits, or simple acts of kindness that could ripple through the lives of others. As seasons changed, the village adapted with grace. Spring brought the renewal of life, with blossoms in every color imaginable and the scent of fresh rain upon the earth. Summer offered long days filled with laughter and work in equal measure, as the villagers tended their crops, harvested fruits, and celebrated the bounty of nature. Autumn painted the land in fiery reds, oranges, and golds, a reminder of the cycles of growth and decline. Winter arrived with quiet dignity, covering the village in snow, inviting reflection, and fostering warmth in homes filled with family, friends, and the comforting scent of baked goods and wood fires. Every season added its own chapter to the ongoing story of the village, its people, and the landscape that cradled them."'
#)
