from PIL import Image
from pathlib import Path
frames=[Image.open(f'work/v2_{i}.png').convert('RGB') for i in range(80)]
frames[0].save('outputs/spells/Avada_II.gif',save_all=True,append_images=frames[1:],duration=40,loop=0,disposal=2)
print(Image.open('outputs/spells/Avada_II.gif').n_frames)

