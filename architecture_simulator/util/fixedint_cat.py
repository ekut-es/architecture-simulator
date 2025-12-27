import fixedint


def concat(*nums: fixedint.FixedInt) -> fixedint.FixedInt:
    """Concatenates the given fixedints.

    Args:
        *nums (fixedint.FixedInt): The integers to be concatenated. The least
            significant bits must be given first, i.e. the first element will
            make the rightmost bits.

    Returns:
        fixedint.FixedInt: The result of concatenating all values.
    """
    width = 0
    val = 0
    for num in nums:
        val += int(num) << width
        width += num.width
    cls = fixedint.FixedInt(width=width, signed=False, mutable=False)
    return cls(val)


def concat32(*nums: fixedint.FixedInt) -> fixedint.UInt32:
    """Concatenates the given fixedints and asserts that the result has 32 bits.

    Raises:
        RuntimeError: Raised when the result is not a UInt32.

    Returns:
        fixedint.UInt32: The result of the concatenation.
    """
    result = concat(*nums)
    if type(result) is not fixedint.UInt32:
        raise RuntimeError(f"Result is not a UInt32 (width {result.width})")
    return result
