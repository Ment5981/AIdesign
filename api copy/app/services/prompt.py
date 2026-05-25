def build_poster_prompt(product_info: dict, width: int, height: int) -> str:
    title = product_info.get("title", "电商商品")
    selling_points = product_info.get("selling_points", "高品质、限时优惠")
    offer = product_info.get("offer", "限时优惠")
    style = product_info.get("style", "高级电商广告海报，干净、强对比、商业化")
    return (
        f"为商品《{title}》生成一张 {width}x{height} 电商广告海报。"
        f"卖点：{selling_points}。优惠信息：{offer}。"
        f"风格：{style}。请尽量避免在图片中直接生成文字，保留足够排版空间，商品主体清晰。"
    )
