import random
from parse_survey import generate_survey_csv

file = open("survey_results.txt", 'r')
survey_dict = {}
curr = ""
for l in file.readlines():
    line = l.strip()
    if line[0] != ">":
        survey_dict[line] = {}
        curr = line
    else:
        ans = line.split(":")
        if ")" in ans[-1][-1]:
            num = int(ans[-1].split()[0])
        else:
            if "%" in ans[-1]:
                num = round(float(ans[-1].strip("%")) * 2.06)
                print(ans, num)
            else:
                num = int(ans[-1])
        survey_dict[curr][":".join(ans[:-1])[1:].strip()] = num

for q in survey_dict:
    print("Q: " + q)
    print("A: " + str(sum(list(survey_dict[q].values()))))

generate_survey_csv(survey_dict, 206)