FROM ros2_fossbot_edu:latest
USER root
RUN mkdir -p /pilot_ws/src && chown -R fossbot:fossbot /pilot_ws
WORKDIR /pilot_ws
COPY --chown=fossbot:fossbot . src/rover_pilot/
USER fossbot
RUN bash -c "source /opt/ros/jazzy/setup.bash && colcon build"