TEMPLATE = lib
TARGET = qeglfs-kms-victara-integration

QT += core-private gui-private platformsupport-private eglfs_device_lib-private

CONFIG += plugin link_pkgconfig
PKGCONFIG += egl gbm libdrm
PKGCONFIG_PRIVATE += libudev

DEFINES += MESA_EGL_NO_X11_HEADERS
INCLUDEPATH += $$PWD/include
QMAKE_LFLAGS += $$QMAKE_LFLAGS_NOUNDEF

SOURCES += \
    qeglfskmsmain.cpp \
    qeglfskmsintegration.cpp \
    qeglfskmsdevice.cpp \
    qeglfskmsscreen.cpp \
    qeglfskmscursor.cpp

HEADERS += \
    qeglfskmsintegration.h \
    qeglfskmsdevice.h \
    qeglfskmsscreen.h \
    qeglfskmscursor.h

OTHER_FILES += eglfs_kms.json

target.path = $$[QT_INSTALL_PLUGINS]/egldeviceintegrations
INSTALLS += target
