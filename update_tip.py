import json
import datetime
import random
import re

with open('tips.json') as f:
    tips = json.load(f)

today = datetime.date.today()
# Random but same for the whole day, different every day
random.seed(today.toordinal())
tip_data = random.choice(tips)

day = today.timetuple().tm_yday
date_str = today.strftime('%d %B %Y')

card = f"""<!-- TIP-START -->
<table align="center"><tr><td align="center" width="700">

### MERCEDES-AMG PETRONAS | LAP {day}

#### {date_str}

> *{tip_data['quote']}*

**— {tip_data['author']}**

📻 **Team Radio:** Box, box. Tip delivered. Push now. Still we rise.

</td></tr></table>
<!-- TIP-END -->"""

with open('README.md') as f:
    readme = f.read()

new_readme = re.sub(
    r'<!-- TIP-START -->.*?<!-- TIP-END -->',
    card,
    readme,
    flags=re.DOTALL
)

with open('README.md', 'w') as f:
    f.write(new_readme)

print(f"Updated with: {tip_data['author']}")
