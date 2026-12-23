/* LD_PRELOAD for tools/check-plugins: takes the sRGB framebuffer out of what a program asks GLX for. Mesa's software
 * renderer has none, and the windows of nih-plug's vizia plugins (JISHYN) abort without one. */
#include <GL/glx.h>
#include <dlfcn.h>

#define FRAMEBUFFER_SRGB_CAPABLE 0x20B2

GLXFBConfig *glXChooseFBConfig(Display *display, int screen, const int *attribs, int *count) {
	static GLXFBConfig *(*next)(Display *, int, const int *, int *);
	int kept[128], n = 0;
	/* Plugins load libGL for themselves only, RTLD_NEXT doesn't see it */
	if (!next) *(void **)&next = dlsym(dlopen("libGL.so.1", RTLD_NOW | RTLD_LOCAL), "glXChooseFBConfig");
	for (; attribs && attribs[0] && n < 126; attribs += 2) {
		if (attribs[0] == FRAMEBUFFER_SRGB_CAPABLE) continue;
		kept[n++] = attribs[0];
		kept[n++] = attribs[1];
	}
	kept[n] = 0;
	return next(display, screen, kept, count);
}
