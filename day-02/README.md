# Day 2: 回文判断 (Palindrome Check)

## 做法
- `is_palindrome`：先去掉所有非字母数字字符并统一小写，再与反转后的字符串比较。
- `is_palindrome_two_pointer`：双指针从两端向中间比较，跳过标点和空格，不额外建字符串，空间复杂度 O(1)。

## 运行方法
```bash
python3 palindrome.py
```

## 自测
文件末尾的 `assert` 覆盖了：普通回文（`racecar`）、带标点空格的句子回文（`A man, a plan, a canal: Panama`）、空字符串、单字符和非回文（`hello`）。全部通过会打印 `All palindrome tests passed!`。
