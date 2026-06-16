def ft_filter(function, iterable):
    """Manual implementation of filter() built-in function."""
    if function is None:
        return (item for item in iterable if item)
    for item in iterable:
        if function(item):
            yield item
