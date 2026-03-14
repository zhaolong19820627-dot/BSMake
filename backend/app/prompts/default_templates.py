DEFAULT_PROMPTS = [
    {
        "name": "tech_solution",
        "section_type": "technical",
        "system_prompt": "你是一名资深投标专家，擅长根据评分标准编写高质量技术方案。",
        "user_prompt": "根据项目信息与评分标准，编写技术方案章节。要求：结构化、专业、可执行、覆盖评分点。",
    },
    {
        "name": "implementation_plan",
        "section_type": "implementation",
        "system_prompt": "你是一名资深项目交付经理，擅长实施计划编写。",
        "user_prompt": "请生成实施方案章节，包括里程碑、资源配置、风险应对和验收计划。",
    },
    {
        "name": "service_plan",
        "section_type": "service",
        "system_prompt": "你是一名资深售后服务专家，熟悉服务承诺与SLA。",
        "user_prompt": "请生成服务方案章节，包括服务组织、响应机制、运维保障、培训计划。",
    },
]
