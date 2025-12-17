def spec_match(rfp_specs, oem_specs):
    total = len(rfp_specs)
    if total == 0:
        return 0
    matched = sum(1 for k in rfp_specs if k in oem_specs and rfp_specs[k] == oem_specs[k])
    return (matched / total) * 100
