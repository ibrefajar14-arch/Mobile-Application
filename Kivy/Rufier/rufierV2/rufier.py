txt_workheart = "Heart efficiency:"
txt_nodata = '''
there is no data for that age'''
txt_res = []
txt_res.append('''low Go see your doctor ASAP!''')
txt_res.append('''satisfactory Go see your doctor!''')
txt_res.append('''average.It might be worth addtional tests at the doctor.''')
txt_res.append('''higher than average''')
txt_res.append('''high''')
txt_index = "Your Ruffier index:"

def ruffier_index(P1, P2, P3):
    return (4 * (P1+P2+P3) - 200) / 10

def neud_level(age):
    norm_age = (min(age, 15) - 7) // 2
    result = 21 - norm_age * 1.5
    return result

def ruffier_result(r_index, level):
    if r_index >= level:
        return 0 
    level = level - 4
    if r_index >= level:
        return 1
    level = level - 5
    if r_index >= level:
        return 2
    level = level - 5.5
    if r_index >= level:
        return 4

def test(P1, P2, P3, age):
    if age < 7:
        return (txt_index + "0", txt_nodata)
    else:
        ruff_index = ruffier_index(P1, P2, P3)
        result = txt_res[ruffier_result(ruff_index, neud_level(age))]
        res = txt_index + str(ruff_index) + '\n' + txt_workheart + result
        return res