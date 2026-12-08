seq = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def find_distance(ins):
    distance = 0
    cur = "r"
    for char in ins:
        is_next = False
        if seq[cur] >= seq[char]:
            is_next = True
        if is_next:
            distance += len(seq) - seq[cur]
            distance += seq[char]
        else:
            distance += seq[char] - seq[cur]
        cur = char
    return distance


def rearrange(ins):
    freq_char = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    chars = "roygbv"
    for char in ins:
        freq_char[char] += 1
    point_right = len(chars) - 1
    ans = ""
    for i in range(freq_char["r"]):
        ans += "r"
    while point_right != 0:
        right_char = chars[point_right]
        if freq_char[right_char] > 0:
            for i in range(freq_char[right_char]):
                ans += right_char
        point_right -= 1
    return ans


test = "vbrvvbbvvrrbrgrgbvvvogobborbvbrggvvgrvbbvgbbbrrvbvbrgvvbrrbgbvbrovvvvoovvbvgorvvbvgbrbvbbrbrgrrrovvorbgrgbrvbvrrrvvvvrobbvrvborrrvbvrvvvorvrgbrbbbgvobbvvvgbobbggbggrrgbovogogvovogrogrvrgvbogbrgbgvorrboggvvvbvvggvvgggvbvorbrbvbvgbrrrvvbvbbgvvvbvbgbobgbgbvvrgroovrvbgbbrbrgbvvogvrrbgbbrvvvoorrrbbrgrgvggvvoovvgvogvbbgbvrvvvgrrbvbrovogbvvovgbgorbrggbrrbrvbrovbvvbrvorgvvrbgvvvoorbbgrvbbbrbrbbgvrrorvvrrbbbovgvrbvbrgbvbbvrvggrbovgbvvrvvvvovbvvorrrvvggogrbbvgbvovggbbgbrrvgrvvrrbovvrrbvvrvgvorobgvbobgrbggvvvbvgbggbrvvoovgbgvvrgrbvvvrrbborbbororvgvbbrrvvbbogrrvvbvobbrbbrvvbvvovvovbovbrbrgbgvbrgrvovvvvrgorrbgbbrgbbbbgrrbgrorrborvvbovovrbgogbgvbvbrrggrvbrbovrbvvrbrovgbgogvbovrrvrgbgrvvvrbggovbbbobbgogrvoovrgrrbobgvrbbbrvrbogbrrvbrovgggggbrovrbvvrbrrbgbvvbvorvbovgbgrgobobrobvvvgbggvboovrrvvbbbgbrvrbbvbbrbgrrbvvvbgvggoborvbbvboobgbbvbogbrrovoobbgvbrvgvborrgrrvvvbovovobrrbovgrvbrgvvgvvbovrgvobvrrvbrgbobbvvbbrgrorvrobbrbbvogbrvbbbvrgrovbvgvvoobobgogoogbbobggrbvrgvvrgbvvbvbgvbobroobobrbvrvbvrbgggovogvrgrbgrovrrvvbbgrrrgbvgrbobbv"
formatted = rearrange(test)
print(formatted)
print("Before", find_distance(test))
print(find_distance(formatted))
