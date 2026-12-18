find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_IEEE802_15_4_NOVA gnuradio-ieee802_15_4_Nova)

FIND_PATH(
    GR_IEEE802_15_4_NOVA_INCLUDE_DIRS
    NAMES gnuradio/ieee802_15_4_Nova/api.h
    HINTS $ENV{IEEE802_15_4_NOVA_DIR}/include
        ${PC_IEEE802_15_4_NOVA_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_IEEE802_15_4_NOVA_LIBRARIES
    NAMES gnuradio-ieee802_15_4_Nova
    HINTS $ENV{IEEE802_15_4_NOVA_DIR}/lib
        ${PC_IEEE802_15_4_NOVA_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-ieee802_15_4_NovaTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_IEEE802_15_4_NOVA DEFAULT_MSG GR_IEEE802_15_4_NOVA_LIBRARIES GR_IEEE802_15_4_NOVA_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_IEEE802_15_4_NOVA_LIBRARIES GR_IEEE802_15_4_NOVA_INCLUDE_DIRS)
