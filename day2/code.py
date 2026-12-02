from collections import Counter

cycle = "roygbv"
cycle_dict = {}
for j,k in enumerate(cycle,1):
    cycle_dict[k] = j

# Part 1
def count_distance(input):
    #  loop through the input O(n)
    current = 'r'
    count = 0
    for step in input:
        if step == current:
            to_add = 6
            count += to_add
        if cycle_dict[step] > cycle_dict[current]:
            to_add = cycle_dict[step] - cycle_dict[current]
            count += to_add
        if cycle_dict[step] < cycle_dict[current]:
            to_add = 6 + (cycle_dict[step] - cycle_dict[current])
            count += to_add
        current = step

    return count

# print(cycle_dict)
# print(count_distance('roygbv'))
# print(count_distance('vbgyor'))
# print(count_distance('vvvvvv'))


inp = "gogvbvbrgbbrrovogvgovgoboobbooogrvogoovbgvvrbbgbgoovrbbvgobgrgbgrvorbovvbbbbbvobgrovoggbvogbgvggggorovbggbogovrrrogvbroovgvoobbgbgoobbggvbgoooggooboobgoorrrovobgbrvogvoggrbogrbovboooborvggvovrbobvooobvbgorobrbgvgobbogbbvvbooobooggobggobovoogvogobobbggbbbbobbbvboovrobrrvgovgrggobvvobrbvvvorbobvoboovrgrobvvoobvbrrbobvooobobovobrovobvvrbbbgvbbrvrovbobgrgvovoobrovrboogggvbboobbvgbbobrvvvorgooogbbggbbrggovgbrrvvrboggbbrbrrvovrbggogvvvvooogobovvggvrboggrgbrbogrvggbbbbbrroogobbgbovrbovovbboggboborbvrvrbgoobbbbobrbvvvgvrbvrvrgbvoobvvvvvbgvbbvbobvgbgvoroborrborrbrbgvobgobrborogbovrorgvgobogvrbvgvbbvgbvorogvobbggbrogooboobrgrbovvbbovgbbrrbgogoorrgbvovvogovogvbggggbbbvogobbgoorbvgvbvrvbbrgggbbrgvoovvgobbbvbogbvbovrgooboogvvbrbovoggrbooogrorgogbrgorrrorvovoovovoogrbgbgvbbbvrvgvobbbvrbgobboovrgvbooooovgboorogbbbbrrvgvgovbogroggbooorvvooovbboobrbbvoobrgbobovvvobooboogbrvvbbbrogrbobrggvborbbogboovoovbovrrobgovgbbbbrbvgrroobovbbrrboorvogobvoovrbbobbgbovbogbgovbrobrgooogrgrbrvvvgobbggorggvrobvgbbvvooogoovrbbvoogvooorv"
print(f"Part 1: {count_distance(inp)}")


# Part 2

def rearrange(input):
    # We want to order things by the most distance
    # Algo-  find how many of each there are, then we will do all r first then go in reverse order of  cycle dict
    counts = Counter(input)
    order = 'rvbgyo'
    rearranged = ''
    for step in order:
        rearranged += step*counts.get(step,0)
    return rearranged


def part_2_solution(input):
    return count_distance(rearrange(input))

tests = {"vrvbvg": 33,
         "groovyyoyo": 55,
         "roygbvroygbvroygbv": 103}

for k,v in tests.items():
    if part_2_solution(k) != v:
        print("Error with part 2", k, part_2_solution(k), v)


print(f"Part 2: {part_2_solution(inp)}")
