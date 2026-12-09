"""
重试配置模块
定义所有与重试相关的关键词配置
"""

# 图片下载相关的错误关键词列表
IMAGE_DOWNLOAD_ERROR_KEYWORDS = [
    "Download the media resource timed out",
    "context deadline exceeded",  # modelscope
    "Unable to download the media",  # modelscope
    "download image error",  # modelscope
    "unspoort image",  # modelscope
    "cannot identify image file",  # openrouter
    "Failed to download multimodal content",
    "Download multimodal file timed out",
    "Invalid image data",
    "image is not valid",
]
MIN_LIMIT_ERROR_KEYWORDS = [
    "Rate limit exceeded: free-models-per-min",  # openrouter
    "is temporarily rate-limited upstream",  # openrouter
]

# 默认的重试关键词列表
DEFAULT_RETRY_KEYWORDS = [
    "Too many requests",
    "频繁操作，请稍后重试",  # gitcode
    "Please retry shortly",  # openrouter
    "Request rate increased too quickly",  # modelscope
    "模型当前访问量过大",  # zhipu
    "Allocated quota exceeded, please increase your quota limit",
    "Max retries exceeded with url",
    "Requests rate limit exceeded, please try again later",
    "Free credits temporarily have rate limits",  # vercel
    "experiencing high traffic right now! Please try again soon",  # cerebras
    "on tokens per minute",  # groq
]

DEFAULT_RETRY_KEYWORDS.extend(MIN_LIMIT_ERROR_KEYWORDS)
DEFAULT_RETRY_KEYWORDS.extend(IMAGE_DOWNLOAD_ERROR_KEYWORDS)

# API限流相关的重试关键词列表
DEFAULT_RETRY_API_KEYWORDS = [
    "Request limit exceeded",  # modelscope
    "You have exceeded",  # modelscope , huggingface
    "We have to rate limit you",  # modelscope
    "make sure your associated",  # modelscope
    "has been exhausted",  # dashscope
    "Rate limit exceeded: free-models-per-day-high-balance",  # openrouter
    "API key USD spend limit exceeded",  # openrouter
    "You exceeded your current quota",  # gemini
    "You have depleted",  # huggingface
    "Tokens per day limit exceeded",  # cerebras_openai
    "Payment required",  # cerebras_openai
    "on tokens per day (TPD)",  # groq
    "'Your project has exceeded its spending cap",  # gemini
    "免费使用额度已用完",  # gitcode , modelscope
    "您的账户已达到速率限制",  # zhipu
    # 模型不存在或没有访问权限
    "not supported",  # openrouter
    "does not exist or you do not have access to it",  # cerebras_openai
    "do not have access",  # vercel
    "no provider supported",  # modelscope
    "not found for API version v1main",  # gemini
    "Invalid model id",  # gitcode
    "Inference Serverless API for this model not found",  # gitcode
]

# 静默的错误标签列表（匹配 error_tag，只有不在静默列表中的错误才打印提示）
SILENT_ERROR_TAGS = [
    "TimeoutError",
    "原始响应中没有choices",
]
