"""
You sit for a while and record part of the stream (your puzzle input). The characters represent groups - sequences that begin with { and end with }. Within a group, there are zero or more other things, separated by commas: either another group or garbage. Since groups can contain other groups, a } only closes the most-recently-opened unclosed group - that is, they are nestable. Your puzzle input represents a single, large group which itself contains many smaller ones.
Sometimes, instead of a group, you will find garbage. Garbage begins with < and ends with >. Between those angle brackets, almost any character can appear, including { and }. Within garbage, < has no special meaning.
In a futile attempt to clean up the garbage, some program has canceled some of the characters within it using !: inside the garbage, any character that comes after ! should be ignored, including <, >, and even another !.
You don't see any characters that deviate from these rules. Outside garbage, you only find well-formed groups, and garbage always terminates according to the rules above.
Part 1 - Score
Here are some self-contained pieces of garbage:
<>, empty garbage.
<random characters>, garbage containing random characters.
<<<<>, because the extra < is ignored.
<{!>}>, because the first > is canceled.
<!!>, because the second ! is canceled, allowing the > to terminate the garbage.
<!!!>>, because the second ! and the first > are canceled.
<{o"i!a,<{i<a>, which ends at the first >.
Here are some examples of whole streams and the number of groups they contain:
{}, 1 group.
{{{}}}, 3 groups.
{{},{}}, also 3 groups.
{{{},{},{{}}}}, 6 groups.
{<{},{},{{}}>}, 1 group (which itself contains garbage).
{<a>,<a>,<a>,<a>}, 1 group.
{{<a>},{<a>},{<a>},{<a>}}, 5 groups.
{{<!>},{<!>},{<!>},{<a>}}, 2 groups (since all but the last > are canceled).
Your goal is to find the total score for all groups in your input. Each group is assigned a score that is one more than the score of the group that immediately contains it. (The outermost group gets a score of 1.)
Part 2 - Non-canceled
Now, you are ready to remove the garbage.
To prove that you have removed it, you need to count all of the characters within the garbage. The leading and trailing < and > don't count, nor do any canceled characters or the ! doing the canceling.
<>, 0 characters.
<random characters>, 17 characters.
<<<<>, 3 characters.
<{!>}>, 2 characters.
<!!>, 0 characters.
<!!!>>, 0 characters.
<{o"i!a,<{i<a>, 10 characters.
How many non-canceled characters are within the garbage in your puzzle input?

"""

function solve(s) {
    let depth = 0;        // which layer I am in
    let score = 0;        // total score
    let garbageCount = 0; // garbage non canceled characters
    let inGarbage = false;
    let cancelNext = false;

    for (let i = 0; i < s.length; i++) {
        const ch = s[i];

        # previous symbol ! ，the next symbol is canceled, skip the loop to next character in for loop
        if (cancelNext) {
            cancelNext = false;
            continue;
        }

        if (inGarbage) {
            if (ch === '!') {
                cancelNext = true;      #! do not count, only count the next character
            } else if (ch === '>') {
                inGarbage = false;      # garbage finish, then return to false
            } else {
                garbageCount++;         # otherwise count garbage items inside
            }
        } else {
            if (ch === '<') {
                inGarbage = true;       # garbage starts from '<', set isGarbage to true
            } else if (ch === '{') {
                depth++;                # get into next layer
                score += depth;         # score is equal to depth counts
            } else if (ch === '}') {
                depth--;                # depth count reduce once get out of }
            }
        }
    }

    return `Score: ${score} Non-canceled: ${garbageCount}`;
}