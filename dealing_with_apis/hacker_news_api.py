import requests
from operator import itemgetter

url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print(f"Status Code: {r.status_code}")

submission_ids = r.json()
submissio_dicts = []
for submission_id in submission_ids[:30]:
    url = f'https://hacker-news.firebaseio.com/v0/item/{submission_id}.json'
    submission_r = requests.get(url)
    print(f"Status Code for submission {submission_id}: {submission_r.status_code}")
    submission = submission_r.json()
    submission_dict = {
        'title': submission['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments' : submission['descendants'],
    }
    submissio_dicts.append(submission_dict)

submissio_dicts = sorted(submissio_dicts, key=itemgetter('comments'), reverse=True)

for submission_dict in submissio_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Discussion link: {submission_dict['hn_link']}")
    print(f"Comments: {submission_dict['comments']}")