#!/usr/bin/env python3
"""Generate the NeetRust interactive website from problems_data.json."""

import json
import re

def extract_fn_signature(code: str) -> str:
    """Extract the function signature from a Rust solution."""
    match = re.search(r'pub fn (\w+)\((.*?)\)\s*(->\s*[^{]+?)?\s*\{', code, re.DOTALL)
    if match:
        fn_name = match.group(1)
        params = match.group(2).strip()
        ret = match.group(3).strip() if match.group(3) else ''
        return f"pub fn {fn_name}({params}) {ret}"
    return ""

def extract_imports(code: str) -> str:
    """Extract use statements from solution code."""
    lines = code.split('\n')
    imports = [l for l in lines if l.strip().startswith('use ')]
    return '\n'.join(imports)

# Test cases for NeetCode 150 problems (by LeetCode ID)
TEST_CASES = {
    217: [
        ("Solution::contains_duplicate(vec![1,2,3,1])", "true"),
        ("Solution::contains_duplicate(vec![1,2,3,4])", "false"),
        ("Solution::contains_duplicate(vec![1,1,1,3,3,4,3,2,4,2])", "true"),
    ],
    242: [
        ('Solution::is_anagram("anagram".to_string(), "nagaram".to_string())', "true"),
        ('Solution::is_anagram("rat".to_string(), "car".to_string())', "false"),
    ],
    1: [
        ("Solution::two_sum(vec![2,7,11,15], 9)", "vec![0,1]"),
        ("Solution::two_sum(vec![3,2,4], 6)", "vec![1,2]"),
    ],
    49: [
        ('{ let mut r = Solution::group_anagrams(vec!["eat","tea","tan","ate","nat","bat"].iter().map(|s| s.to_string()).collect()); r.iter_mut().for_each(|v| v.sort()); r.sort(); let mut e = vec![vec!["ate","eat","tea"],vec!["bat"],vec!["nat","tan"]].iter().map(|v| v.iter().map(|s| s.to_string()).collect::<Vec<_>>()).collect::<Vec<_>>(); e.iter_mut().for_each(|v| v.sort()); e.sort(); r == e }', "true"),
    ],
    347: [
        ('{ let mut r = Solution::top_k_frequent(vec![1,1,1,2,2,3], 2); r.sort(); r }', "{ let mut e = vec![1,2]; e.sort(); e }"),
    ],
    238: [
        ("Solution::product_except_self(vec![1,2,3,4])", "vec![24,12,8,6]"),
        ("Solution::product_except_self(vec![-1,1,0,-3,3])", "vec![0,0,9,0,0]"),
    ],
    36: [
        ('Solution::is_valid_sudoku(vec![vec![\'5\',\'3\',\'.\',\'.\',\'7\',\'.\',\'.\',\'.\',\'.\'],vec![\'6\',\'.\',\'.\',\'1\',\'9\',\'5\',\'.\',\'.\',\'.\'],vec![\'.\',\'9\',\'8\',\'.\',\'.\',\'.\',\'.\',\'6\',\'.\'],vec![\'8\',\'.\',\'.\',\'.\',\'6\',\'.\',\'.\',\'.\',\'3\'],vec![\'4\',\'.\',\'.\',\'8\',\'.\',\'3\',\'.\',\'.\',\'1\'],vec![\'7\',\'.\',\'.\',\'.\',\'2\',\'.\',\'.\',\'.\',\'6\'],vec![\'.\',\'6\',\'.\',\'.\',\'.\',\'.\',\'2\',\'8\',\'.\'],vec![\'.\',\'.\',\'.\',\'4\',\'1\',\'9\',\'.\',\'.\',\'5\'],vec![\'.\',\'.\',\'.\',\'.\',\'8\',\'.\',\'.\',\'7\',\'9\']])', "true"),
    ],
    128: [
        ("Solution::longest_consecutive(vec![100,4,200,1,3,2])", "4"),
        ("Solution::longest_consecutive(vec![0,3,7,2,5,8,4,6,0,1])", "9"),
    ],
    125: [
        ('Solution::is_palindrome("A man, a plan, a canal: Panama".to_string())', "true"),
        ('Solution::is_palindrome("race a car".to_string())', "false"),
    ],
    167: [
        ("Solution::two_sum(vec![2,7,11,15], 9)", "vec![1,2]"),
        ("Solution::two_sum(vec![2,3,4], 6)", "vec![1,3]"),
    ],
    15: [
        ('{ let mut r = Solution::three_sum(vec![-1,0,1,2,-1,-4]); r.sort(); r }', "vec![vec![-1,-1,2],vec![-1,0,1]]"),
    ],
    11: [
        ("Solution::max_area(vec![1,8,6,2,5,4,8,3,7])", "49"),
    ],
    42: [
        ("Solution::trap(vec![0,1,0,2,1,0,1,3,2,1,2,1])", "6"),
        ("Solution::trap(vec![4,2,0,3,2,5])", "9"),
    ],
    121: [
        ("Solution::max_profit(vec![7,1,5,3,6,4])", "5"),
        ("Solution::max_profit(vec![7,6,4,3,1])", "0"),
    ],
    3: [
        ('Solution::length_of_longest_substring("abcabcbb".to_string())', "3"),
        ('Solution::length_of_longest_substring("bbbbb".to_string())', "1"),
        ('Solution::length_of_longest_substring("pwwkew".to_string())', "3"),
    ],
    424: [
        ('Solution::character_replacement("ABAB".to_string(), 2)', "4"),
        ('Solution::character_replacement("AABABBA".to_string(), 1)', "4"),
    ],
    567: [
        ('Solution::check_inclusion("ab".to_string(), "eidbaooo".to_string())', "true"),
        ('Solution::check_inclusion("ab".to_string(), "eidboaoo".to_string())', "false"),
    ],
    76: [
        ('Solution::min_window("ADOBECODEBANC".to_string(), "ABC".to_string())', '"BANC".to_string()'),
    ],
    239: [
        ("Solution::max_sliding_window(vec![1,3,-1,-3,5,3,6,7], 3)", "vec![3,3,5,5,6,7]"),
    ],
    20: [
        ('Solution::is_valid("()".to_string())', "true"),
        ('Solution::is_valid("()[]{}".to_string())', "true"),
        ('Solution::is_valid("(]".to_string())', "false"),
    ],
    155: [
        ('{ let mut s = MinStack::new(); s.push(-2); s.push(0); s.push(-3); let min1 = s.get_min(); s.pop(); let top = s.top(); let min2 = s.get_min(); (min1, top, min2) }', "(-3, 0, -2)"),
    ],
    150: [
        ('Solution::eval_rpn(vec!["2","1","+","3","*"].iter().map(|s| s.to_string()).collect())', "9"),
    ],
    22: [
        ('{ let mut r = Solution::generate_parenthesis(3); r.sort(); r.len() }', "5"),
    ],
    739: [
        ("Solution::daily_temperatures(vec![73,74,75,71,69,72,76,73])", "vec![1,1,4,2,1,1,0,0]"),
    ],
    853: [
        ("Solution::car_fleet(12, vec![10,8,0,5,3], vec![2,4,1,1,3])", "3"),
    ],
    84: [
        ("Solution::largest_rectangle_area(vec![2,1,5,6,2,3])", "10"),
    ],
    704: [
        ("Solution::search(vec![-1,0,3,5,9,12], 9)", "4"),
        ("Solution::search(vec![-1,0,3,5,9,12], 2)", "-1"),
    ],
    74: [
        ("Solution::search_matrix(vec![vec![1,3,5,7],vec![10,11,16,20],vec![23,30,34,60]], 3)", "true"),
    ],
    875: [
        ("Solution::min_eating_speed(vec![3,6,7,11], 8)", "4"),
        ("Solution::min_eating_speed(vec![30,11,23,4,20], 5)", "30"),
    ],
    153: [
        ("Solution::find_min(vec![3,4,5,1,2])", "1"),
        ("Solution::find_min(vec![4,5,6,7,0,1,2])", "0"),
    ],
    33: [
        ("Solution::search(vec![4,5,6,7,0,1,2], 0)", "4"),
        ("Solution::search(vec![4,5,6,7,0,1,2], 3)", "-1"),
    ],
    981: [
        ('{ let mut t = TimeMap::new(); t.set("foo".to_string(), "bar".to_string(), 1); t.get("foo".to_string(), 1) }', '"bar".to_string()'),
    ],
    4: [
        ("Solution::find_median_sorted_arrays(vec![1,3], vec![2])", "2.0"),
        ("Solution::find_median_sorted_arrays(vec![1,2], vec![3,4])", "2.5"),
    ],
    287: [
        ("Solution::find_duplicate(vec![1,3,4,2,2])", "2"),
        ("Solution::find_duplicate(vec![3,1,3,4,2])", "3"),
    ],
    208: [
        ('{ let mut t = Trie::new(); t.insert("apple".to_string()); let r1 = t.search("apple".to_string()); let r2 = t.search("app".to_string()); let r3 = t.starts_with("app".to_string()); t.insert("app".to_string()); let r4 = t.search("app".to_string()); (r1,r2,r3,r4) }', "(true, false, true, true)"),
    ],
    1046: [
        ("Solution::last_stone_weight(vec![2,7,4,1,8,1])", "1"),
    ],
    973: [
        ('{ let mut r = Solution::k_closest(vec![vec![1,3],vec![-2,2]], 1); r }', "vec![vec![-2,2]]"),
    ],
    215: [
        ("Solution::find_kth_largest(vec![3,2,1,5,6,4], 2)", "5"),
    ],
    621: [
        ('Solution::least_interval(vec![\'A\',\'A\',\'A\',\'B\',\'B\',\'B\'], 2)', "8"),
    ],
    78: [
        ('{ let mut r = Solution::subsets(vec![1,2,3]); r.sort(); r.len() }', "8"),
    ],
    39: [
        ('{ let mut r = Solution::combination_sum(vec![2,3,6,7], 7); r.iter_mut().for_each(|v| v.sort()); r.sort(); r }', "vec![vec![2,2,3],vec![7]]"),
    ],
    46: [
        ('{ let mut r = Solution::permute(vec![1,2,3]); r.sort(); r.len() }', "6"),
    ],
    90: [
        ('{ let mut r = Solution::subsets_with_dup(vec![1,2,2]); r.sort(); r.len() }', "6"),
    ],
    40: [
        ('{ let mut r = Solution::combination_sum2(vec![10,1,2,7,6,1,5], 8); r.iter_mut().for_each(|v| v.sort()); r.sort(); r }', "vec![vec![1,1,6],vec![1,2,5],vec![1,7],vec![2,6]]"),
    ],
    79: [
        ('Solution::exist(vec![vec![\'A\',\'B\',\'C\',\'E\'],vec![\'S\',\'F\',\'C\',\'S\'],vec![\'A\',\'D\',\'E\',\'E\']], "ABCCED".to_string())', "true"),
    ],
    131: [
        ('{ let r = Solution::partition("aab".to_string()); r.len() }', "2"),
    ],
    17: [
        ('{ let mut r = Solution::letter_combinations("23".to_string()); r.sort(); r }', '{ let mut e = vec!["ad","ae","af","bd","be","bf","cd","ce","cf"].iter().map(|s| s.to_string()).collect::<Vec<_>>(); e.sort(); e }'),
    ],
    51: [
        ("Solution::solve_n_queens(4).len()", "2"),
    ],
    200: [
        ('Solution::num_islands(vec![vec![\'1\',\'1\',\'1\',\'1\',\'0\'],vec![\'1\',\'1\',\'0\',\'1\',\'0\'],vec![\'1\',\'1\',\'0\',\'0\',\'0\'],vec![\'0\',\'0\',\'0\',\'0\',\'0\']])', "1"),
    ],
    695: [
        ("Solution::max_area_of_island(vec![vec![0,0,1,0,0,0,0,1,0,0,0,0,0],vec![0,0,0,0,0,0,0,1,1,1,0,0,0],vec![0,1,1,0,1,0,0,0,0,0,0,0,0],vec![0,1,0,0,1,1,0,0,1,0,1,0,0],vec![0,1,0,0,1,1,0,0,1,1,1,0,0],vec![0,0,0,0,0,0,0,0,0,0,1,0,0],vec![0,0,0,0,0,0,0,1,1,1,0,0,0],vec![0,0,0,0,0,0,0,1,1,0,0,0,0]])", "6"),
    ],
    994: [
        ("Solution::oranges_rotting(vec![vec![2,1,1],vec![1,1,0],vec![0,1,1]])", "4"),
    ],
    207: [
        ("Solution::can_finish(2, vec![vec![1,0]])", "true"),
        ("Solution::can_finish(2, vec![vec![1,0],vec![0,1]])", "false"),
    ],
    210: [
        ('{ let r = Solution::find_order(2, vec![vec![1,0]]); r.len() > 0 }', "true"),
    ],
    684: [
        ("Solution::find_redundant_connection(vec![vec![1,2],vec![1,3],vec![2,3]])", "vec![2,3]"),
    ],
    127: [
        ('Solution::ladder_length("hit".to_string(), "cog".to_string(), vec!["hot","dot","dog","lot","log","cog"].iter().map(|s| s.to_string()).collect())', "5"),
    ],
    1584: [
        ("Solution::min_cost_connect_points(vec![vec![0,0],vec![2,2],vec![3,10],vec![5,2],vec![7,0]])", "20"),
    ],
    743: [
        ("Solution::network_delay_time(vec![vec![2,1,1],vec![2,3,1],vec![3,4,1]], 4, 2)", "2"),
    ],
    778: [
        ("Solution::swim_in_water(vec![vec![0,2],vec![1,3]])", "3"),
    ],
    787: [
        ("Solution::find_cheapest_price(4, vec![vec![0,1,100],vec![1,2,100],vec![2,0,100],vec![1,3,600],vec![2,3,200]], 0, 3, 1)", "700"),
    ],
    70: [
        ("Solution::climb_stairs(2)", "2"),
        ("Solution::climb_stairs(3)", "3"),
    ],
    746: [
        ("Solution::min_cost_climbing_stairs(vec![10,15,20])", "15"),
        ("Solution::min_cost_climbing_stairs(vec![1,100,1,1,1,100,1,1,100,1])", "6"),
    ],
    198: [
        ("Solution::rob(vec![1,2,3,1])", "4"),
        ("Solution::rob(vec![2,7,9,3,1])", "12"),
    ],
    213: [
        ("Solution::rob(vec![2,3,2])", "3"),
        ("Solution::rob(vec![1,2,3,1])", "4"),
    ],
    647: [
        ('Solution::count_substrings("abc".to_string())', "3"),
        ('Solution::count_substrings("aaa".to_string())', "6"),
    ],
    91: [
        ('Solution::num_decodings("12".to_string())', "2"),
        ('Solution::num_decodings("226".to_string())', "3"),
    ],
    322: [
        ("Solution::coin_change(vec![1,5,11], 11)", "1"),
        ("Solution::coin_change(vec![2], 3)", "-1"),
    ],
    152: [
        ("Solution::max_product(vec![2,3,-2,4])", "6"),
    ],
    139: [
        ('Solution::word_break("leetcode".to_string(), vec!["leet","code"].iter().map(|s| s.to_string()).collect())', "true"),
    ],
    300: [
        ("Solution::length_of_lis(vec![10,9,2,5,3,7,101,18])", "4"),
    ],
    416: [
        ("Solution::can_partition(vec![1,5,11,5])", "true"),
        ("Solution::can_partition(vec![1,2,3,5])", "false"),
    ],
    62: [
        ("Solution::unique_paths(3, 7)", "28"),
        ("Solution::unique_paths(3, 2)", "3"),
    ],
    1143: [
        ('Solution::longest_common_subsequence("abcde".to_string(), "ace".to_string())', "3"),
    ],
    309: [
        ("Solution::max_profit(vec![1,2,3,0,2])", "3"),
    ],
    518: [
        ("Solution::change(5, vec![1,2,5])", "4"),
    ],
    494: [
        ("Solution::find_target_sum_ways(vec![1,1,1,1,1], 3)", "5"),
    ],
    97: [
        ('Solution::is_interleave("aabcc".to_string(), "dbbca".to_string(), "aadbbcbcac".to_string())', "true"),
    ],
    329: [
        ("Solution::longest_increasing_path(vec![vec![9,9,4],vec![6,6,8],vec![2,1,1]])", "4"),
    ],
    115: [
        ('Solution::num_distinct("rabbbit".to_string(), "rabbit".to_string())', "3"),
    ],
    72: [
        ('Solution::min_distance("horse".to_string(), "ros".to_string())', "3"),
    ],
    312: [
        ("Solution::max_coins(vec![3,1,5,8])", "167"),
    ],
    10: [
        ('Solution::is_match("aa".to_string(), "a*".to_string())', "true"),
        ('Solution::is_match("ab".to_string(), ".*".to_string())', "true"),
    ],
    53: [
        ("Solution::max_sub_array(vec![-2,1,-3,4,-1,2,1,-5,4])", "6"),
    ],
    55: [
        ("Solution::can_jump(vec![2,3,1,1,4])", "true"),
        ("Solution::can_jump(vec![3,2,1,0,4])", "false"),
    ],
    45: [
        ("Solution::jump(vec![2,3,1,1,4])", "2"),
    ],
    134: [
        ("Solution::can_complete_circuit(vec![1,2,3,4,5], vec![3,4,5,1,2])", "3"),
    ],
    846: [
        ("Solution::is_n_straight_hand(vec![1,2,3,6,2,3,4,7,8], 3)", "true"),
    ],
    1899: [
        ("Solution::merge_triplets(vec![vec![2,5,3],vec![1,8,4],vec![1,7,5]], vec![2,7,5])", "true"),
    ],
    763: [
        ('Solution::partition_labels("ababcbacadefegdehijhklij".to_string())', "vec![9,7,8]"),
    ],
    678: [
        ('Solution::check_valid_string("()".to_string())', "true"),
        ('Solution::check_valid_string("(*)".to_string())', "true"),
    ],
    57: [
        ("Solution::insert(vec![vec![1,3],vec![6,9]], vec![2,5])", "vec![vec![1,5],vec![6,9]]"),
    ],
    56: [
        ("Solution::merge(vec![vec![1,3],vec![2,6],vec![8,10],vec![15,18]])", "vec![vec![1,6],vec![8,10],vec![15,18]]"),
    ],
    435: [
        ("Solution::erase_overlap_intervals(vec![vec![1,2],vec![2,3],vec![3,4],vec![1,3]])", "1"),
    ],
    54: [
        ("Solution::spiral_order(vec![vec![1,2,3],vec![4,5,6],vec![7,8,9]])", "vec![1,2,3,6,9,8,7,4,5]"),
    ],
    202: [
        ("Solution::is_happy(19)", "true"),
        ("Solution::is_happy(2)", "false"),
    ],
    66: [
        ("Solution::plus_one(vec![1,2,3])", "vec![1,2,4]"),
        ("Solution::plus_one(vec![9])", "vec![1,0]"),
    ],
    50: [
        ("Solution::my_pow(2.0, 10)", "1024.0"),
    ],
    43: [
        ('Solution::multiply("2".to_string(), "3".to_string())', '"6".to_string()'),
        ('Solution::multiply("123".to_string(), "456".to_string())', '"56088".to_string()'),
    ],
    136: [
        ("Solution::single_number(vec![2,2,1])", "1"),
        ("Solution::single_number(vec![4,1,2,1,2])", "4"),
    ],
    338: [
        ("Solution::count_bits(5)", "vec![0,1,1,2,1,2]"),
    ],
    268: [
        ("Solution::missing_number(vec![3,0,1])", "2"),
        ("Solution::missing_number(vec![0,1])", "2"),
    ],
    371: [
        ("Solution::get_sum(1, 2)", "3"),
        ("Solution::get_sum(-2, 3)", "1"),
    ],
    7: [
        ("Solution::reverse(123)", "321"),
        ("Solution::reverse(-123)", "-321"),
    ],
}

def generate_starter_code(problem_id, code):
    """Generate starter code template for a problem."""
    sig = extract_fn_signature(code)
    imports = extract_imports(code)
    if not sig:
        return "struct Solution;\n\n" + imports + "\n\nimpl Solution {\n    // TODO: implement\n}\n\nfn main() {\n    println!(\"Implement your solution!\");\n}"

    starter = ""
    if imports:
        starter += imports + "\n\n"
    starter += "struct Solution;\n\n"
    starter += "impl Solution {\n    " + sig + " {\n        todo!()\n    }\n}\n\n"

    tests = TEST_CASES.get(problem_id, [])
    starter += "fn main() {\n"
    if tests:
        for expr, expected in tests:
            starter += "    assert_eq!(" + expr + ", " + expected + ");\n"
        starter += '    println!("All tests passed! \\u{2714}");\n'
    else:
        starter += '    // Add your test cases here\n'
        starter += '    // Example: assert_eq!(Solution::function_name(args), expected);\n'
        starter += '    println!("Add test cases and run!");\n'
    starter += "}\n"

    return starter


def load_descriptions():
    """Load all problem descriptions from the three description files."""
    import sys
    sys.path.insert(0, '/Users/zach/Desktop/neet_rust')
    from descriptions import DESCRIPTIONS
    from descriptions_part2 import PART2
    from descriptions_part3 import PART3
    all_desc = {}
    all_desc.update(DESCRIPTIONS)
    all_desc.update(PART2)
    all_desc.update(PART3)
    return all_desc


def main():
    with open('/Users/zach/Desktop/neet_rust/problems_data.json', 'r') as f:
        data = json.load(f)

    # Load problem descriptions
    all_descriptions = load_descriptions()

    # Generate starter code and add descriptions for each problem
    for cat in data['categories']:
        for prob in cat['problems']:
            prob['starter'] = generate_starter_code(prob['id'], prob['code'])
            prob['description'] = all_descriptions.get(prob['id'], '')

    # Escape the data for JSON embedding in HTML
    data_json = json.dumps(data, ensure_ascii=False)

    # Count problems
    total = sum(len(c['problems']) for c in data['categories'])
    easy = sum(1 for c in data['categories'] for p in c['problems'] if p['difficulty'] == 'Easy')
    med = sum(1 for c in data['categories'] for p in c['problems'] if p['difficulty'] == 'Medium')
    hard = sum(1 for c in data['categories'] for p in c['problems'] if p['difficulty'] == 'Hard')

    # Read the HTML template
    with open('/Users/zach/Desktop/neet_rust/template.html', 'r') as f:
        html_template = f.read()

    # Substitute placeholders
    html_content = html_template.replace('__DATA_JSON__', data_json)
    html_content = html_content.replace('__EASY_COUNT__', str(easy))
    html_content = html_content.replace('__MED_COUNT__', str(med))
    html_content = html_content.replace('__HARD_COUNT__', str(hard))
    html_content = html_content.replace('__TOTAL_COUNT__', str(total))

    with open('/Users/zach/Desktop/neet_rust/index.html', 'w') as f:
        f.write(html_content)

    print(f"Generated index.html with {total} problems ({easy} Easy, {med} Medium, {hard} Hard)")


if __name__ == '__main__':
    main()
