/*
 * Actuator node: subscribes to /sensor/temperature and /sensor/pressure and
 * publishes /actuator/status (1.0 = active, 0.0 = inactive).
 *
 * Structure follows the official micro-ROS first-application tutorial
 * (https://micro.ros.org/docs/tutorials/core/first_application_linux/),
 * written against the plain rcl API so it builds on a ROS 2 Linux host.
 * Thresholds can be overridden with the TEMP_THRESH and PRESS_THRESH
 * environment variables.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <unistd.h>
#include <rcl/rcl.h>
#include <rcl/error_handling.h>
#include <std_msgs/msg/float32.h>

#define RCCHECK(fn) { rcl_ret_t temp_rc = fn; if((temp_rc != RCL_RET_OK)){printf("Failed: %d\n",(int)temp_rc); return 1;}}
#define DEFAULT_TEMP_THRESH 26.0f
#define DEFAULT_PRESS_THRESH 105.0f

static float temp_thresh = DEFAULT_TEMP_THRESH;
static float press_thresh = DEFAULT_PRESS_THRESH;

rcl_subscription_t temp_sub, press_sub;
rcl_publisher_t status_pub;
std_msgs__msg__Float32 temp_msg, press_msg, status_msg;
rcl_node_t node;
rcl_allocator_t allocator;
rcl_context_t context;
rcl_init_options_t init_options;
bool active = false;
bool temp_over = false;
bool press_over = false;

/* Publish a status message only when the combined state changes. */
static void update_status(void) {
    bool now_active = temp_over || press_over;
    if (now_active != active) {
        active = now_active;
        status_msg.data = active ? 1.0f : 0.0f;
        rcl_publish(&status_pub, &status_msg, NULL);
        printf(active ? "ACTUATOR ACTIVATED\n" : "ACTUATOR DEACTIVATED\n");
        fflush(stdout);
    }
}

void temp_cb(const void * m) {
    const std_msgs__msg__Float32 * msg = (const std_msgs__msg__Float32 *)m;
    printf("Actuator: temp=%.2f C\n", msg->data);
    temp_over = msg->data > temp_thresh;
    update_status();
}

void press_cb(const void * m) {
    const std_msgs__msg__Float32 * msg = (const std_msgs__msg__Float32 *)m;
    printf("Actuator: press=%.2f kPa\n", msg->data);
    press_over = msg->data > press_thresh;
    update_status();
}

int main(int argc, char * argv[]) {
    const char * v;
    if ((v = getenv("TEMP_THRESH")) != NULL) temp_thresh = strtof(v, NULL);
    if ((v = getenv("PRESS_THRESH")) != NULL) press_thresh = strtof(v, NULL);
    allocator = rcl_get_default_allocator();
    context = rcl_get_zero_initialized_context();
    init_options = rcl_get_zero_initialized_init_options();
    RCCHECK(rcl_init_options_init(&init_options, allocator));
    RCCHECK(rcl_init(argc, argv, &init_options, &context));
    
    const rcl_node_options_t node_ops = rcl_node_get_default_options();
    RCCHECK(rcl_node_init(&node, "actuator_node", "", &context, &node_ops));
    
    const rcl_subscription_options_t sub_ops = rcl_subscription_get_default_options();
    RCCHECK(rcl_subscription_init(&temp_sub, &node, ROSIDL_GET_MSG_TYPE_SUPPORT(std_msgs, msg, Float32), "/sensor/temperature", &sub_ops));
    RCCHECK(rcl_subscription_init(&press_sub, &node, ROSIDL_GET_MSG_TYPE_SUPPORT(std_msgs, msg, Float32), "/sensor/pressure", &sub_ops));
    
    const rcl_publisher_options_t pub_ops = rcl_publisher_get_default_options();
    RCCHECK(rcl_publisher_init(&status_pub, &node, ROSIDL_GET_MSG_TYPE_SUPPORT(std_msgs, msg, Float32), "/actuator/status", &pub_ops));
    
    printf("Actuator Node started\n");
    while(rcl_context_is_valid(&context)) {
        // Simple polling approach (pattern from the official tutorial)
        rcl_ret_t ret;
        ret = rcl_take(&temp_sub, &temp_msg, NULL, NULL);
        if (ret == RCL_RET_OK) {
            temp_cb(&temp_msg);
        }
        ret = rcl_take(&press_sub, &press_msg, NULL, NULL);
        if (ret == RCL_RET_OK) {
            press_cb(&press_msg);
        }
        usleep(100000); // 100ms
    }
    RCCHECK(rcl_subscription_fini(&temp_sub, &node));
    RCCHECK(rcl_subscription_fini(&press_sub, &node));
    RCCHECK(rcl_publisher_fini(&status_pub, &node));
    RCCHECK(rcl_node_fini(&node));
    RCCHECK(rcl_shutdown(&context));
    RCCHECK(rcl_init_options_fini(&init_options));
    return 0;
}
