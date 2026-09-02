class Solution:
	def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
		if len(strs) == 1:
			return [strs]

		dicts = []
		result = []

		for i in range(len(strs)):
			d = {}
			seen = set()

			for j in range(len(strs[i])):
				if strs[i][j] in seen:
					d[strs[i][j]] += 1
				else:
					d[strs[i][j]] = 1
					seen.add(strs[i][j])

			if len(dicts) == 0:
				dicts.append(d)
				result.append([strs[i]])
				continue

			for k in range(len(dicts)):
				if dicts[k] == d:
					result[k].append(strs[i])
					break
			else:
				dicts.append(d)
				result.append([strs[i]])
		
		return result