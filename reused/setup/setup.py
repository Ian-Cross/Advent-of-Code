import os
import sys
import re
import requests
from markdownify import markdownify
from bs4 import BeautifulSoup

YEAR = 0
DAY = 0
USER_AGENT = "github.com/Ian-Cross/Advent-of-Code by iancross216@gmail.com"


def aoc_headers():
    return {
        "cookie": f"session={os.environ['session']};",
        "User-Agent": USER_AGENT,
    }


def fetch_input(year, day):
    response = requests.get(
        f'https://adventofcode.com/{year}/day/{int(day)}/input',
        headers=aoc_headers()
    )
    return(response.text)


def fetch_story(year, day):
    response = requests.get(
        f"https://adventofcode.com/{year}/day/{int(day)}",
        headers=aoc_headers()
    )
    return(response.text)


def extract_story(content):
    soup_aisle = BeautifulSoup(content, features="lxml")
    soup_cans = soup_aisle.find_all("article")

    html_soup = []
    for can in soup_cans:
        title = can.find_all("h2")[0].text
        title = re.sub(" ?--- ?", "", title)
        can.h2.decompose()
        if ("Day" in title):
            html_soup.append(f"<h1>Advent of Code {title}</h1>")
            html_soup.append("<h2>Part 1</h2>")
        else:
            html_soup.append("<h2>Part 2</h2>")
        html_soup.append(str(can))

    opened_soup = "".join(html_soup)
    return markdownify(opened_soup)


def extract_test_cases(content):
    """Every <pre> example on the page, in page order."""
    soup_aisle = BeautifulSoup(content, features="lxml")
    test_cases = []
    for pre in soup_aisle.find_all("pre"):
        codes = pre("code")
        test_cases.append(codes[-1].text if codes else pre.text)
    return test_cases


def test_file_name(index):
    """0 -> test.txt, 1 -> test2.txt, ..."""
    return "test.txt" if index == 0 else f"test{index + 1}.txt"


def extract_test_answer(content, part):
    soup_aisle = BeautifulSoup(content, features="lxml")
    articles = soup_aisle.find_all("article")
    if (len(articles) < int(part)):
        raise Exception("Part number is too high for this day")
    code_blocks = articles[int(part)-1].find_all("code")
    if (len(code_blocks) == 0):
        raise Exception("No code blocks found in article")

    # Answers are <code><em>x</em></code> or <em><code>x</code></em>; take the last.
    answer = None
    for tag in articles[int(part)-1].find_all(["code", "em"]):
        if tag.name == "code" and tag.em:
            answer = tag.em.text
        elif tag.name == "em" and tag.code and tag.text.strip() == tag.code.text.strip():
            answer = tag.code.text
    return answer


def make_startup_file(path):
    os.mkdir(path)
    data = None
    template_path = os.getcwd() + "/reused/setup/template.txt"
    with open(template_path, "r") as file:
        data = file.read()

    input_file_path = "/".join(path.split("/")[-2:])
    data = re.sub("INSERT_FILE_PATH", f'"{input_file_path}/test.txt"', data)

    with open(path + "/main.py", "w") as file:
        file.write(data)


def make_day_files(year, day):
    if year not in os.listdir():
        os.mkdir(year)
    else:
        print("Already have year directory")

    file_path = os.getcwd() + "/" + year
    if "day"+day not in os.listdir(file_path):
        make_startup_file(file_path + "/day" + day)
    else:
        print("Already have day directory")


def make_readme(year, day):
    try:
        os.environ['session']
    except KeyError:
        load_env("./reused/.env")

    content = fetch_story(year, day)
    markdown = extract_story(content)
    with open(f"{year}/day{day}/README.md", "w") as output:
        output.write(markdown)


def make_input(year, day):
    file_path = f'{os.getcwd()}/{year}/day{day}'
    if "input.txt" not in os.listdir(file_path):
        input_text = fetch_input(year, day)
        with open(f"{year}/day{day}/input.txt", "w") as output:
            output.write(input_text)
    else:
        print("Already have input file")


def make_test(year, day):
    # Re-running after part 1 picks up part 2's examples; existing files are kept.
    file_path = f'{os.getcwd()}/{year}/day{day}'
    test_cases = extract_test_cases(fetch_story(year, day)) or ["n/a"]
    existing = os.listdir(file_path)
    for index, test_case in enumerate(test_cases):
        name = test_file_name(index)
        if name in existing:
            continue
        with open(f"{file_path}/{name}", "w") as output:
            output.write(test_case)
        print(f"Wrote {name}")


def get_test_answer(year, day, part):
    try:
        os.environ['session']
    except KeyError:
        load_env("./reused/.env")

    content = fetch_story(year, day)
    return extract_test_answer(content, part)


def load_env(path):
    with open(path, "r") as env_file:
        data = env_file.readlines()
        for line in data:
            envs = line.split("=", 1)
            os.environ[envs[0]] = envs[1].strip()


def setup(year, day):
    load_env("./reused/.env")
    make_day_files(year or YEAR, day or DAY)
    make_input(year or YEAR, day or DAY)
    make_test(year or YEAR, day or DAY)
    make_readme(year or YEAR, day or DAY)


if __name__ == "__main__":
    YEAR = sys.argv[1]
    DAY = sys.argv[2]
    setup(YEAR, DAY)
