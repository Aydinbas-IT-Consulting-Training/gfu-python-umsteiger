# Translate this Java code with SLF4J to Python with loguru:
#
# private static final Logger log = LoggerFactory.getLogger(Checkout.class);
#
# log.info("Bestellung {} für {} angelegt", orderId, customer);
# if (total > 1000) {
#     log.warn("Große Bestellung {}: {} EUR", orderId, total);
# }

order_id, customer, total = 17, "Ada", 1250.0
